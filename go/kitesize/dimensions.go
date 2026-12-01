package kitesize

func Wingspan(leftWing, rightWing int) int {
	return leftWing + rightWing
}

func PanelWidth(sailWidth, panels int) (int, bool) {
	if panels == 0 {
		return 0, false
	}

	return sailWidth / panels, true
}
