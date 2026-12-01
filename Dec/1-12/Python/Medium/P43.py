from itertools import izip_longest

class Solution:
    def multiply(self, num1, num2):
        if num1 == "0" or num2 == "0":
            return "0"

        # Reverse both numbers.
        first_number = num1[::-1]
        second_number = num2[::-1]

        results = []

        for index, digit in enumerate(second_number):
            results.append(
                self.multiply_one_digit(digit, index, first_number)
            )

        # Add all results together.
        answer = self.sum_results(results)

        # Reverse answer and join digits.
        return "".join(str(digit) for digit in reversed(answer))

    def multiply_one_digit(self, digit2, num_zeros, first_number):
        current_result = [0] * num_zeros
        carry = 0

        for digit1 in first_number:
            multiplication = int(digit1) * int(digit2) + carry

            carry = multiplication // 10
            current_result.append(multiplication % 10)

        if carry != 0:
            current_result.append(carry)

        return current_result

    def sum_results(self, results):
        answer = results.pop()

        for result in results:
            new_answer = []
            carry = 0

            for digit1, digit2 in izip_longest(
                result, answer, fillvalue=0
            ):
                curr_sum = digit1 + digit2 + carry

                carry = curr_sum // 10
                new_answer.append(curr_sum % 10)

            if carry != 0:
                new_answer.append(carry)

            answer = new_answer

        return answer