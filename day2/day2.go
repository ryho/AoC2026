package main

import (
	"fmt"
	"log"
	"os"
	"slices"
)

func main() {
	result := followPath(testInput1)
	fmt.Printf("result %v\n", result)
	result = followPath(testInput2)
	fmt.Printf("result %v\n", result)
	result = followPath(testInput3)
	fmt.Printf("result %v\n", result)

	data, err := os.ReadFile("day2/input.txt")
	if err != nil {
		log.Fatal(err)
	}
	result = followPath(string(data))
	fmt.Printf("result %v\n", result)

	result = followLongestPath(string(data))
	fmt.Printf("result %v\n", result)

}

func followPath(input string) int {
	lastI := 0
	var totalLength int
	for _, c := range input {
		if c == '\n' {
			continue
		}
		i := slices.Index(pathPatternSlice, c)
		if i == -1 {
			panic("invalid input")
		}
		if i == lastI {
			totalLength += len(pathPatternSlice)
		} else if i > lastI {
			totalLength += i - lastI
		} else {
			totalLength += len(pathPatternSlice) - lastI + i
		}
		lastI = i
	}
	return totalLength
}

func followLongestPath(input string) int {
	var newPath []rune
	for _, c := range preferenceOrder {
		for _, c2 := range input {
			if c2 == c {
				newPath = append(newPath, c)
			}
		}
	}

	return followPath(string(newPath))
}

var pathPatternSlice = []rune{'r', 'o', 'y', 'g', 'b', 'v'}

var preferenceOrder = []rune{'r', 'v', 'b', 'g', 'y', 'o'}

const testInput1 = `roygbv`
const testInput2 = `vbgyor`
const testInput3 = `vvvvvv`
