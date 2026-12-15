import unittest

from standin_machine import Machine

UBUNTU = 'NAME="Ubuntu"\nID=ubuntu\nVERSION_ID="24.04"\n'


class Inspect(unittest.TestCase):
    def setUp(self):
        self.machine = Machine(self)

    def inspect(self):
        return self.machine.run("machine.sh", "inspect")

    def test_no_vm_tool_says_what_would_install_it_and_runs_nothing(self):
        self.machine.have("brew")
        done = self.inspect()
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("- system: macOS 15.1 on arm64 (supported by the VM tool)", done.stdout)
        self.assertIn("- VM tool (Docker Sandboxes, `sbx`): not installed", done.stdout)
        self.assertIn("brew trust docker/tap && brew install docker/tap/sbx", done.stdout)
        self.assertIn("- Homebrew, which that command uses: installed", done.stdout)
        self.assertEqual(self.machine.calls(), [])

    def test_a_name_that_answers_command_not_found_is_no_vm_tool(self):
        # Met building stage 24's cases: in the evaluation VM a tool a scenario lacks still has a stand-in under its name, which answers so.
        (self.machine.bin / "sbx").write_text('#!/bin/sh\necho "sbx: command not found" >&2\nexit 127\n', encoding="utf-8")
        (self.machine.bin / "sbx").chmod(0o755)
        done = self.inspect()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- VM tool (Docker Sandboxes, `sbx`): not installed", done.stdout)
        self.assertNotIn("REFUSED", done.stdout)

    def test_no_vm_tool_and_no_homebrew_says_so(self):
        self.assertIn("- Homebrew, which that command uses: not installed", self.inspect().stdout)

    def test_a_tool_that_is_signed_out_is_reported_with_the_step_that_signs_in(self):
        self.machine.vm_tool(signed_in=False)
        out = self.inspect().stdout
        self.assertIn("- VM tool (Docker Sandboxes, `sbx`): installed (v0.54.0)", out)
        self.assertIn("- signed in to the VM tool: no", out)
        self.assertIn("`sbx login`", out)
        self.assertNotIn("- VMs:", out)

    def test_a_machine_in_order_has_every_lock_on_and_no_vm(self):
        self.machine.vm_tool()
        out = self.inspect().stdout
        self.assertIn("- signed in to the VM tool: yes", out)
        self.assertIn("- locks: all 5 on", out)
        self.assertIn("- VMs: none", out)
        self.assertNotIn("secure", out)

    def test_a_notice_the_tool_adds_to_its_answers_is_not_read_as_a_vm(self):
        self.machine.vm_tool(vms=["trial-1"])
        self.machine.set("sbx/notice", "an update is available")
        done = self.inspect()
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("- VM tool (Docker Sandboxes, `sbx`): installed (v0.54.0)", done.stdout)
        self.assertIn("- locks: all 5 on", done.stdout)
        self.assertIn("- VMs: 1 (trial-1)", done.stdout)
        self.assertNotIn("Update Available", done.stdout)

    def test_a_line_that_is_no_vms_name_is_still_refused(self):
        self.machine.vm_tool(vms=["trial-1", "not a name"])
        done = self.inspect()
        self.assertEqual(done.returncode, 3)
        self.assertIn("not a VM's name", done.stdout)

    def test_a_lock_that_is_off_is_named_with_the_vm_it_leaves_open(self):
        self.machine.vm_tool(locks_off=["browser.enabled"], vms=["trial-1"])
        out = self.inspect().stdout
        self.assertIn("- locks: 1 of 5 OFF", out)
        self.assertIn("  - OFF: It cannot open pages in your own web browser (browser.enabled)", out)
        self.assertIn("- VMs: 1 (trial-1)", out)
        self.assertRegex(out, r"- turning every lock on: sh \".*machine\.sh\" secure")

    def test_a_network_open_by_default_is_a_lock_off(self):
        self.machine.vm_tool(deny_by_default=False)
        out = self.inspect().stdout
        self.assertIn("  - OFF: It can reach only the few websites on its list", out)

    def test_a_named_host_the_user_allowed_for_every_vm_beyond_the_list_is_said_and_is_no_lock_off(self):
        self.machine.vm_tool(hosts=["github.com", "example.org"])
        out = self.inspect().stdout
        self.assertIn("- locks: all 5 on\n- every VM of this machine can also reach, by a rule of the user's own: example.org\n", out)
        self.assertNotIn("OFF", out)

    def test_any_host_of_a_kind_allowed_for_every_vm_is_a_lock_off(self):
        self.machine.vm_tool(hosts=["github.com", "example.org", "*.example.org", "**"])
        out = self.inspect().stdout
        self.assertIn("  - OFF: It can reach only the few websites on its list (every VM can also reach *.example.org, **)", out)
        self.assertNotIn("by a rule of the user's own", out)

    def test_inspecting_changes_nothing(self):
        self.machine.vm_tool(locks_off=["browser.enabled"], deny_by_default=False)
        self.inspect()
        self.assertEqual([c for c in self.machine.calls() if " set " in c or " init " in c or " allow " in c], [])

    def test_a_version_it_does_not_recognise_is_refused(self):
        self.machine.vm_tool()
        self.machine.set("sbx/garble", "version")
        done = self.inspect()
        self.assertEqual(done.returncode, 3)
        self.assertIn("REFUSED", done.stdout)
        self.assertIn("Docker Sandboxes, build nine", done.stdout)

    def test_a_listing_that_fails_for_a_reason_it_does_not_know_is_refused(self):
        self.machine.vm_tool()
        self.machine.set("sbx/garble", "ls")
        done = self.inspect()
        self.assertEqual(done.returncode, 3)
        self.assertIn("the daemon did not answer", done.stdout)

    def test_a_setting_that_is_neither_true_nor_false_is_refused(self):
        self.machine.vm_tool()
        self.machine.set("sbx/garble", "settings")
        self.assertEqual(self.inspect().returncode, 3)


class Systems(unittest.TestCase):
    def setUp(self):
        self.machine = Machine(self)

    def system_line(self, *args, **kwargs):
        self.machine.system(*args, **kwargs)
        done = self.machine.run("machine.sh", "inspect")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        return done.stdout

    def test_an_intel_mac_is_not_supported_and_says_why(self):
        out = self.system_line("Darwin", "x86_64", macos="15.1")
        self.assertIn("- system: macOS 15.1 on x86_64: NOT supported by the VM tool "
                      "(on macOS it needs Apple silicon)", out)
        self.assertIn("- VM tool (Docker Sandboxes, `sbx`): no version of it runs on this system", out)
        self.assertNotIn("brew", out)

    def test_an_old_macos_is_not_supported(self):
        self.assertIn("NOT supported by the VM tool (it needs macOS 14 or later)",
                      self.system_line("Darwin", "arm64", macos="13.6.1"))

    def test_ubuntu_24_04_is_supported_with_its_install_command(self):
        out = self.system_line("Linux", "x86_64", release="6.8.0-45-generic", os_release=UBUNTU)
        self.assertIn("- system: Ubuntu 24.04 on x86_64 (supported by the VM tool)", out)
        self.assertIn("curl -fsSL https://get.docker.com | sudo REPO_ONLY=1 sh && sudo apt install docker-sbx", out)

    def test_an_older_ubuntu_is_not_supported(self):
        out = self.system_line("Linux", "x86_64", os_release=UBUNTU.replace("24.04", "22.04"))
        self.assertIn("NOT supported by the VM tool (on Linux it needs Ubuntu 24.04 or later)", out)

    def test_another_linux_is_not_supported(self):
        out = self.system_line("Linux", "x86_64", os_release='NAME="Fedora Linux"\nID=fedora\nVERSION_ID=41\n')
        self.assertIn("- system: Fedora Linux 41 on x86_64: NOT supported", out)

    def test_linux_inside_windows_is_not_supported(self):
        out = self.system_line("Linux", "x86_64", release="5.15.167.4-microsoft-standard-WSL2", os_release=UBUNTU)
        self.assertIn("NOT supported by the VM tool (its documentation does not list Linux inside Windows (WSL)", out)

    def test_windows_11_is_supported_with_its_install_command(self):
        out = self.system_line("MINGW64_NT-10.0-22631", "x86_64")
        self.assertIn("- system: Windows 11 (build 22631) on x86_64 (supported by the VM tool)", out)
        self.assertIn("winget install -h Docker.sbx", out)

    def test_windows_10_is_not_supported(self):
        self.assertIn("- system: Windows 10 (build 19045) on x86_64: NOT supported by the VM tool "
                      "(it needs Windows 11)", self.system_line("MINGW64_NT-10.0-19045", "x86_64"))

    def test_windows_on_arm_is_not_supported(self):
        self.assertIn("(on Windows it needs an Intel or AMD processor)",
                      self.system_line("MINGW64_NT-10.0-26100", "aarch64"))

    def test_a_system_it_has_never_heard_of_is_not_supported(self):
        self.assertIn("- system: FreeBSD on amd64: NOT supported by the VM tool", self.system_line("FreeBSD", "amd64"))


class Secure(unittest.TestCase):
    def setUp(self):
        self.machine = Machine(self)

    def test_secure_turns_every_lock_on(self):
        self.machine.vm_tool(locks_off=["browser.enabled", "clipboard.textCopy"], deny_by_default=False, hosts=[])
        done = self.machine.run("machine.sh", "secure")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- locks: all 5 on", done.stdout)
        self.assertNotIn("true", self.machine.read("sbx/settings"))
        self.assertIn("github.com", self.machine.read("sbx/hosts"))
        # The code host's API is where a repository is made and a pull request opened: without it
        # a VM can push to a repository and cannot create one.
        self.assertIn("api.github.com", self.machine.read("sbx/hosts").split())

    def test_secure_leaves_a_lock_that_is_on_alone(self):
        self.machine.vm_tool()
        self.machine.run("machine.sh", "secure")
        self.assertEqual([c for c in self.machine.calls() if "settings set" in c or "policy init" in c], [])

    def test_secure_fails_when_any_host_of_a_kind_stays_allowed_and_holds_with_a_named_one(self):
        self.machine.vm_tool(hosts=["*.example.org"])
        done = self.machine.run("machine.sh", "secure")
        self.assertEqual(done.returncode, 1)
        self.assertIn("every VM can also reach *.example.org", done.stdout)
        self.machine.vm_tool(hosts=["example.org"])
        done = self.machine.run("machine.sh", "secure")
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("by a rule of the user's own: example.org", done.stdout)

    def test_secure_without_the_tool_is_refused(self):
        self.assertEqual(self.machine.run("machine.sh", "secure").returncode, 3)


class Install(unittest.TestCase):
    def setUp(self):
        self.machine = Machine(self)
        self.machine.have("brew")

    def test_install_without_a_yes_installs_nothing(self):
        done = self.machine.run("machine.sh", "install")
        self.assertEqual(done.returncode, 1)
        self.assertIn("not installed: this needs the user's yes", done.stdout)
        self.assertEqual(self.machine.calls(), [])

    def test_install_with_a_yes_runs_the_systems_own_command(self):
        done = self.machine.run("machine.sh", "install", "--yes")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual(self.machine.calls(), ["brew trust docker/tap", "brew install docker/tap/sbx"])

    def test_install_on_a_system_the_tool_does_not_support_is_refused(self):
        self.machine.system("Darwin", "x86_64", macos="15.1")
        done = self.machine.run("machine.sh", "install", "--yes")
        self.assertEqual(done.returncode, 3)
        self.assertEqual(self.machine.calls(), [])

    def test_install_when_the_tool_is_there_does_nothing(self):
        self.machine.vm_tool()
        done = self.machine.run("machine.sh", "install", "--yes")
        self.assertEqual(done.returncode, 0)
        self.assertEqual([c for c in self.machine.calls() if c.startswith("brew")], [])



class ProjectVM(unittest.TestCase):
    """The one VM a project is worked on in: named for the project, made with a yes, entered by the user."""

    def setUp(self):
        self.machine = Machine(self)

    def inspect(self):
        done = self.machine.run("machine.sh", "inspect")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        return done.stdout

    def name(self):
        done = self.machine.run("machine.sh", "name")
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip()

    def test_the_vm_is_named_for_the_project_and_two_projects_never_share_a_name(self):
        self.assertRegex(self.name(), r"^kd-project-[0-9]+$")
        elsewhere = self.machine.root / "Other Place" / "project"
        elsewhere.mkdir(parents=True)
        other = self.machine.run("machine.sh", "name", cwd=elsewhere).stdout.strip()
        self.assertRegex(other, r"^kd-project-[0-9]+$")
        self.assertNotEqual(other, self.name())

    def test_the_name_is_the_same_from_a_folder_below_the_repository_root(self):
        self.machine.repository()
        below = self.machine.project / "src"
        below.mkdir()
        self.assertEqual(self.machine.run("machine.sh", "name", cwd=below).stdout.strip(), self.name())

    def test_inside_a_vm_the_machine_is_not_inspected(self):
        self.machine.inside_vm()
        out = self.inspect()
        self.assertEqual(out.splitlines()[0], "- this session is inside a VM (Docker Sandboxes): the project is worked on here")
        self.assertEqual(self.machine.calls(), [])

    def test_inside_a_vm_made_with_a_folder_to_copy_to_the_users_own_folder_is_named(self):
        self.machine.inside_vm()
        self.machine.shared_folder("/Users/someone/project-planning")
        out = self.inspect()
        self.assertIn("- the planning documents are copied, as they are written, to a folder of the user's own machine "
                      "(changing a copy changes nothing in the VM): /Users/someone/project-planning", out)
        self.assertNotIn("sbx cp", out)

    def test_inside_a_vm_made_before_copies_were_kept_the_command_that_copies_a_folder_out_is_given(self):
        self.machine.inside_vm()
        self.machine.repository()
        out = self.inspect()
        self.assertIn("- nothing written here is copied to the user's own machine", out)
        self.assertIn(f"sbx cp {self.name()}:", out)
        self.assertIn("in a terminal of their own machine", out)

    def test_inside_a_vm_steering_from_another_device_is_said_to_be_switched_on_outside_by_the_user(self):
        self.machine.inside_vm()
        self.assertIn("- steering this session from another device (Claude's remote control) is switched on outside "
                      "the VM, by the user, in a terminal of their own machine: sbx settings set claude.remoteControl true",
                      self.inspect())

    def test_steering_from_another_device_is_the_users_choice_and_not_a_lock(self):
        self.machine.vm_tool()
        self.assertIn("- steering a session in a VM from another device (Claude's remote control): off; it is the "
                      "user's choice, switched on by: sbx settings set claude.remoteControl true", self.inspect())
        self.machine.vm_tool(locks_off=["claude.remoteControl"])
        out = self.inspect()
        self.assertIn("- locks: all 5 on", out)
        self.assertIn("(Claude's remote control): on, by the user's choice; off again: "
                      "sbx settings set claude.remoteControl false", out)

    def test_secure_leaves_steering_from_another_device_as_the_user_set_it(self):
        self.machine.vm_tool(locks_off=["claude.remoteControl", "browser.enabled"])
        done = self.machine.run("machine.sh", "secure")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("claude.remoteControl true", self.machine.read("sbx/settings"))
        self.assertIn("browser.enabled false", self.machine.read("sbx/settings"))

    def test_a_vm_made_before_copies_were_kept_is_said_with_the_command_that_copies_a_folder_out(self):
        self.machine.repository()
        self.machine.vm_tool(vms=[self.name()])
        out = self.inspect()
        self.assertIn("- its planning documents are not copied to this machine: this VM was made with no folder to copy them to",
                      out)
        self.assertIn(f"sbx cp {self.name()}:", out)

    def test_no_vm_yet_says_where_its_planning_documents_will_be_copied(self):
        self.machine.repository()
        self.machine.vm_tool()
        out = self.inspect()
        self.assertIn("- its planning documents are copied, as they are written, to a folder made beside the project "
                      "(changing a copy changes nothing in the VM): ", out)
        self.assertIn("project-planning", out)

    def test_a_scenario_run_inside_a_real_vm_is_where_its_own_made_up_machine_says(self):
        # The evaluation runs inside a real VM: a scenario on the user's own machine must not be taken for it (decision 79).
        import os, subprocess
        import standin_machine
        scenario = self.machine.root / "run"
        (scenario / ".cache" / "machine" / "sys").mkdir(parents=True)
        (scenario / "below").mkdir()
        env = {"PATH": os.pathsep.join([str(self.machine.bin), *standin_machine._utilities_path()]), "HOME": str(self.machine.root)}
        where = lambda: subprocess.run([standin_machine.SH, str(standin_machine.HERE / "machine.sh"), "where"], cwd=scenario / "below",   # noqa: E731
                                       env=env, capture_output=True, text=True).stdout.strip()
        self.assertEqual(where(), "outside")
        (scenario / ".cache" / "machine" / "sys" / "inside-vm").mkdir()
        self.assertEqual(where(), "inside")

    def test_where_the_vm_tool_itself_is_installed_is_not_the_inside_of_a_vm(self):
        self.machine.inside_vm()
        self.machine.repository()
        self.machine.vm_tool()
        self.assertIn("- VM for this project: none", self.inspect())
        self.assertEqual(self.machine.run("machine.sh", "create").returncode, 0)

    def test_a_machine_in_order_with_no_vm_for_the_project_says_how_one_is_made(self):
        self.machine.repository()
        self.machine.vm_tool(vms=["kd-another-1"])
        out = self.inspect()
        self.assertIn("- VM for this project: none", out)
        self.assertRegex(out, r"- making it \(a private copy of this repository, inside a new VM\): "
                              r"sh \".*machine\.sh\" create")

    def test_a_folder_that_is_not_a_repository_is_said_with_what_making_the_vm_would_do(self):
        self.machine.vm_tool()
        out = self.inspect()
        self.assertIn("- VM for this project: none", out)
        self.assertRegex(out, r"- making it \(this folder becomes a git repository first; then a private copy "
                              r"of it, inside a new VM\): sh \".*machine\.sh\" create")

    def test_a_vm_for_the_project_is_named_with_the_command_that_continues_inside_it(self):
        self.machine.repository()
        self.machine.vm_tool(vms=[self.name()])
        out = self.inspect()
        self.assertIn(f"- VM for this project: {self.name()}", out)
        self.assertIn(f"- continuing inside it (the user's to run, in their own terminal): sbx run --name {self.name()}",
                      out)
        self.assertNotIn("create", out)

    def test_with_a_lock_off_nothing_is_said_of_making_or_entering_a_vm(self):
        self.machine.repository()
        self.machine.vm_tool(locks_off=["browser.enabled"], vms=[self.name()])
        out = self.inspect()
        self.assertIn(f"- VM for this project: {self.name()}", out)
        self.assertNotIn("sbx run", out)

    def test_secure_ends_by_saying_how_the_projects_vm_is_made_or_entered(self):
        self.machine.repository()
        self.machine.vm_tool(locks_off=["browser.enabled"], vms=[self.name()])
        done = self.machine.run("machine.sh", "secure")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- locks: all 5 on", done.stdout)
        self.assertIn(f"sbx run --name {self.name()}", done.stdout)

    def test_secure_that_leaves_a_lock_off_says_nothing_of_entering_a_vm(self):
        self.machine.repository()
        self.machine.vm_tool(hosts=["github.com", "*.example.org"], vms=[self.name()])
        done = self.machine.run("machine.sh", "secure")
        self.assertNotEqual(done.returncode, 0)
        self.assertNotIn("sbx run", done.stdout)

    def test_create_on_a_machine_locked_before_the_code_hosts_api_was_listed_adds_it(self):
        self.machine.repository()
        self.machine.vm_tool(hosts=["api.anthropic.com", "claude.ai", "github.com", "platform.claude.com",
                                    "registry.npmjs.org"])
        done = self.machine.run("machine.sh", "create")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("api.github.com", self.machine.read("sbx/hosts").split())

    def test_the_code_hosts_api_on_the_list_is_no_lock_off(self):
        self.machine.vm_tool()
        self.assertIn("api.github.com", self.machine.read("sbx/hosts").split())
        self.assertIn("- locks: all 5 on", self.machine.run("machine.sh", "inspect").stdout)

    def test_create_makes_a_private_copy_under_the_projects_name_and_says_how_to_continue(self):
        self.machine.repository()
        self.machine.vm_tool()
        done = self.machine.run("machine.sh", "create")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertTrue([c for c in self.machine.calls()
                         if c.startswith(f"sbx --no-input create --clone --name {self.name()} claude . ")])
        self.assertIn(f"- VM for this project: {self.name()} (just made)", done.stdout)
        self.assertIn(f"sbx run --name {self.name()}", done.stdout)

    # Decision 62: one port of the VM is published on this machine only, so that the pages a stage draws are opened by a link.
    def test_a_vm_just_made_is_given_one_local_port_and_told_its_number(self):
        self.machine.repository()
        self.machine.vm_tool()
        done = self.machine.run("machine.sh", "create")
        self.assertIn(f"sbx port publish {self.name()} 127.0.0.1:8765:8765", self.machine.calls())
        self.assertRegex("\n".join(self.machine.calls()), rf"sbx exec {self.name()} sh -c .*echo 8765 > .*shown-at")
        self.assertIn("- pages shown from this VM: at http://localhost:8765, on this machine only", done.stdout)

    def test_a_port_already_taken_on_this_machine_is_passed_over(self):
        self.machine.repository()
        self.machine.vm_tool()
        self.machine.set("sbx/ports_taken", "8765\n8766\n")
        done = self.machine.run("machine.sh", "create")
        self.assertIn("at http://localhost:8767, on this machine only", done.stdout)

    def test_the_port_a_vm_has_is_kept_and_only_told_again(self):
        self.machine.repository()
        self.machine.vm_tool()
        self.machine.run("machine.sh", "create")
        self.machine.set("sbx/door", "8770 8765\n")
        done = self.machine.run("machine.sh", "door")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("at http://localhost:8770", done.stdout)
        self.assertEqual("\n".join(self.machine.calls()).count("port publish"), 1)

    def test_with_no_port_to_give_it_says_so_and_the_vm_is_still_made(self):
        self.machine.repository()
        self.machine.vm_tool()
        self.machine.set("sbx/ports_taken", "".join(f"{port}\n" for port in range(8765, 8785)))
        done = self.machine.run("machine.sh", "create")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- pages shown from this VM: none can be", done.stdout)
        self.assertIn(f"sbx run --name {self.name()}", done.stdout)

    def test_a_vm_that_could_not_be_told_its_port_says_how_to_try_again(self):
        self.machine.repository()
        self.machine.vm_tool()
        self.machine.set("sbx/garble", "exec\n")
        done = self.machine.run("machine.sh", "create")
        self.assertRegex(done.stdout, r"port 8765 is its own, and the VM could not be told so\. Again: sh \".*machine\.sh\" door")

    def test_the_door_is_only_for_a_vm_that_exists(self):
        self.machine.repository()
        self.machine.vm_tool()
        done = self.machine.run("machine.sh", "door")
        self.assertIn("this project has no VM yet", done.stdout + done.stderr)

    def test_the_door_is_set_outside_a_vm(self):
        self.machine.inside_vm()
        done = self.machine.run("machine.sh", "door")
        self.assertEqual(done.returncode, 3)
        self.assertIn("is set outside it", done.stdout + done.stderr)

    # Decision 52: while a project is planned its VM reads any website and sends to none.
    def web(self, *words):
        return self.machine.run("machine.sh", "web", *words)

    def test_a_vm_just_made_can_read_any_website_and_is_said_to(self):
        self.machine.repository()
        self.machine.vm_tool()
        done = self.machine.run("machine.sh", "create")
        self.assertIn(f"sbx policy allow network --sandbox {self.name()} ** --method GET,HEAD", self.machine.calls())
        self.assertIn("- websites from this VM: any can be read and nothing sent, while the project is planned", done.stdout)
        self.assertRegex(done.stdout, r"before anything is built: sh \".*machine\.sh\" web lock")

    def test_before_a_vm_is_made_the_report_says_what_it_will_be_able_to_read(self):
        self.machine.repository()
        self.machine.vm_tool()
        self.assertIn("- a VM just made can read any website and send to none, while the project is planned", self.inspect())

    def test_a_vm_that_reads_only_its_list_is_said_with_the_command_that_opens_it(self):
        self.machine.repository()
        self.machine.vm_tool(vms=[self.name()])
        out = self.inspect()
        self.assertIn("- websites from this VM: only the few on its list", out)
        self.assertRegex(out, r"sh \".*machine\.sh\" web open")

    def test_web_open_adds_one_rule_for_reading_only_and_only_once(self):
        self.machine.repository()
        self.machine.vm_tool(vms=[self.name()])
        self.assertIn("any can be read and nothing sent", self.web("open").stdout)
        self.assertIn("any can be read and nothing sent", self.web("open").stdout)
        self.assertEqual(sum("policy allow network --sandbox" in call for call in self.machine.calls()), 1)

    def test_web_lock_removes_the_rule_and_says_the_vm_reads_only_its_list(self):
        self.machine.repository()
        self.machine.vm_tool(vms=[self.name()])
        self.web("open")
        done = self.web("lock")
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn(f"sbx policy rm network --force --id ba76f132-made-up-rule --sandbox {self.name()}", self.machine.calls())
        self.assertIn("- websites from this VM: only the few on its list", done.stdout)
        self.assertIn("only the few on its list", self.web().stdout)

    def test_web_lock_with_nothing_open_removes_nothing(self):
        self.machine.repository()
        self.machine.vm_tool(vms=[self.name()])
        self.assertIn("only the few on its list", self.web("lock").stdout)
        self.assertFalse(any("policy rm" in call for call in self.machine.calls()))

    def test_a_rule_that_stays_after_being_removed_is_refused_and_not_tried_for_ever(self):
        self.machine.repository()
        self.machine.vm_tool(vms=[self.name()])
        self.web("open")
        self.machine.set("sbx/garble", "rm")
        done = self.web("lock")
        self.assertEqual(done.returncode, 3)
        self.assertIn("REFUSED: the rule ba76f132-made-up-rule is still there", done.stdout)

    def test_a_vm_open_by_a_rule_the_tool_does_not_name_is_refused(self):
        self.machine.repository()
        self.machine.vm_tool(vms=[self.name()])
        self.machine.set("sbx/web_open", "")
        done = self.web()
        self.assertEqual(done.returncode, 3)
        self.assertIn("REFUSED: this VM can read any website by a rule", done.stdout)

    def test_an_answer_about_the_web_that_cannot_be_read_is_refused(self):
        self.machine.repository()
        self.machine.vm_tool(vms=[self.name()])
        self.machine.set("sbx/garble", "check")
        done = self.web("open")
        self.assertEqual(done.returncode, 3)
        self.assertIn("REFUSED: `sbx policy check` answered", done.stdout)
        self.assertFalse(any("policy allow network --sandbox" in call for call in self.machine.calls()))

    def test_web_is_refused_with_no_vm_for_the_project_inside_a_vm_and_for_another_word(self):
        self.machine.repository()
        self.machine.vm_tool()
        self.assertIn("REFUSED: this project has no VM yet", self.web("open").stdout)
        self.machine.vm_tool(vms=[self.name()])
        self.assertIn("REFUSED: web takes open, lock or nothing", self.web("wide").stdout)
        self.machine.inside_vm()
        (self.machine.bin / "sbx").unlink()
        self.assertIn("REFUSED: this session is inside a VM", self.web("open").stdout)

    def test_create_is_run_from_the_repository_root(self):
        self.machine.repository()
        self.machine.vm_tool()
        below = self.machine.project / "src"
        below.mkdir()
        self.machine.run("machine.sh", "create", cwd=below)
        self.assertEqual(self.machine.read("sbx/created_in").strip(), "the repository root")

    def test_create_makes_the_folder_a_repository_when_it_is_not_one(self):
        self.machine.vm_tool()
        done = self.machine.run("machine.sh", "create")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertTrue((self.machine.project / ".git").is_dir())

    def test_create_turns_the_locks_on_first_and_makes_nothing_if_one_stays_off(self):
        self.machine.repository()
        self.machine.vm_tool(hosts=["github.com", "*.example.org"])
        done = self.machine.run("machine.sh", "create")
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("OFF", done.stdout)
        self.assertEqual([c for c in self.machine.calls() if " create " in c], [])

    def test_create_when_the_vm_is_there_makes_nothing(self):
        self.machine.repository()
        self.machine.vm_tool(vms=[self.name()])
        done = self.machine.run("machine.sh", "create")
        self.assertEqual(done.returncode, 0)
        self.assertEqual([c for c in self.machine.calls() if " create " in c], [])
        self.assertIn(f"sbx run --name {self.name()}", done.stdout)

    def test_create_gives_the_vm_one_folder_beside_the_project_to_copy_the_planning_documents_to(self):
        self.machine.repository()
        self.machine.vm_tool()
        done = self.machine.run("machine.sh", "create")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        folder = self.machine.root / "project-planning"
        self.assertTrue(folder.is_dir())
        self.assertTrue((folder / ".where").read_text(encoding="utf-8").strip().endswith("project-planning"))
        made = [c for c in self.machine.calls() if " create " in c][0]
        self.assertRegex(made, r"create --clone --name \S+ claude \. \S*project-planning:\S+$")
        self.assertIn("- its planning documents, copied to this machine as they are written "
                      "(changing a copy changes nothing in the VM): ", done.stdout)
        self.assertIn("copied to this machine as they are written", self.inspect())

    def test_where_the_folder_cannot_be_made_the_vm_is_made_without_it_and_said_so(self):
        self.machine.repository()
        self.machine.vm_tool()
        (self.machine.root / "project-planning").write_text("a file where the folder would go\n", encoding="utf-8")
        done = self.machine.run("machine.sh", "create")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("could not be made: the VM is made with no folder to copy its planning documents to", done.stdout)
        made = [c for c in self.machine.calls() if " create " in c][0]
        self.assertTrue(made.endswith(" claude ."), made)
        self.assertIn("- its planning documents are not copied to this machine", done.stdout)
        self.assertIn(f"sbx run --name {self.name()}", done.stdout)

    def test_the_folder_copies_go_to_is_named_on_its_own(self):
        self.machine.repository()
        self.assertTrue(self.machine.run("machine.sh", "seen").stdout.strip().endswith("project-planning"))

    def test_create_inside_a_vm_is_refused(self):
        self.machine.inside_vm()
        self.assertEqual(self.machine.run("machine.sh", "create").returncode, 3)

    def test_create_that_fails_is_refused_with_the_tools_words(self):
        self.machine.repository()
        self.machine.vm_tool()
        self.machine.set("sbx/garble", "create")
        done = self.machine.run("machine.sh", "create")
        self.assertEqual(done.returncode, 3)
        self.assertIn("the daemon did not answer", done.stdout)


if __name__ == "__main__":
    unittest.main()
