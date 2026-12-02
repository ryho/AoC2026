package main

import (
	"fmt"
	"log"
	"os"
	"slices"
	"strconv"
	"strings"
)

func main() {
	result := multiplyThreeMostCommon(exampleInput)
	fmt.Printf("result %v\n", result)

	data, err := os.ReadFile("day1/input.txt")
	if err != nil {
		log.Fatal(err)
	}
	result = multiplyThreeMostCommon(string(data))
	fmt.Printf("result %v\n", result)

	result = multiplyThreeLeastCommon(string(data))
	fmt.Printf("result %v\n", result)
}

func processInput(input string) [][2]int {
	words := strings.Split(input, "\n")
	var nums []int
	for _, word := range words {
		if word == "" {
			continue
		}
		num, err := strconv.Atoi(word)
		if err != nil {
			panic(err)
		}
		nums = append(nums, num)
	}
	counts := map[int]int{}
	for _, num := range nums {
		counts[num]++
	}
	fmt.Printf("counts %v\n", counts)
	var countsList [][2]int
	for num, count := range counts {
		countsList = append(countsList, [2]int{num, count})
	}
	return countsList
}

func multiplyThreeMostCommon(input string) int {
	countsList := processInput(input)

	slices.SortFunc(countsList, func(a, b [2]int) int {
		return b[1] - a[1]
	})

	fmt.Printf("countsList %v\n", countsList)

	if len(countsList) < 3 {
		panic("not enough numbers")
	}

	return countsList[0][0] * countsList[1][0] * countsList[2][0]
}

func multiplyThreeLeastCommon(input string) int {
	countsList := processInput(input)

	slices.SortFunc(countsList, func(a, b [2]int) int {
		return a[1] - b[1]
	})

	fmt.Printf("countsList %v\n", countsList)

	if len(countsList) < 3 {
		panic("not enough numbers")
	}

	return countsList[0][0] * countsList[1][0] * countsList[2][0]
}

const exampleInput = `57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76`
