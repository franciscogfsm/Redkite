package cmd

func applyResumeEnv(env map[string]string, thread string, latest bool) {
	switch {
	case latest:
		env["REDKITE_RESUME_LATEST"] = "true"
	case thread == "picker":
		env["REDKITE_RESUME_PICKER"] = "true"
	case thread != "":
		env["REDKITE_THREAD_ID"] = thread
	}
}
