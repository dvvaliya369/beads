//go:build unix || linux || darwin

package main

import (
	"os"
	"os/exec"
	"syscall"
)

var daemonSignals = []os.Signal{syscall.SIGTERM, syscall.SIGINT, syscall.SIGHUP}

// configureDaemonProcess sets up platform-specific process attributes for daemon
func configureDaemonProcess(cmd *exec.Cmd) {
	// Setsid creates a new session and makes the process a session leader,
	// detaching it from the controlling terminal. This ensures the daemon
	// continues running even if the parent process exits.
	//
	// On macOS, this causes the process to be reparented to PID 1 (launchd)
	// when the parent exits, which is the expected behavior for a daemon.
	//
	// Setpgid creates a new process group, further isolating the daemon
	// from the parent process's process group.
	cmd.SysProcAttr = &syscall.SysProcAttr{
		Setsid:  true,
		Setpgid: true,
	}
}

func sendStopSignal(process *os.Process) error {
	return process.Signal(syscall.SIGTERM)
}

func isReloadSignal(sig os.Signal) bool {
	return sig == syscall.SIGHUP
}

func isProcessRunning(pid int) bool {
	return syscall.Kill(pid, 0) == nil
}
