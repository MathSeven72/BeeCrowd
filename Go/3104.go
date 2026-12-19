package main

import (
	"fmt"
	"strconv"
)

func divisaoLonga(A string, B int) int {
	resto := 0
	for _, c := range A {
		digit, _ := strconv.Atoi(string(c))
		resto = (resto*10 + digit) % B
	}
	return resto
}

func main() {
	var A string
	fmt.Scanln(&A)
	var B int
	fmt.Scanln(&B)

	resto := divisaoLonga(A, B)

	fmt.Println(resto)
}
/*Time limit exceeded*/