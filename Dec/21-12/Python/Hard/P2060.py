class Solution:
    def possiblyEquals(self, s1, s2):
        m, n = len(s1), len(s2)
        memo = {}

        def dfs(i, j, which, rest):
            state = (i, j, which, rest)

            if state in memo:
                return memo[state]

            if which == 0:
                if j == n:
                    result = (i == m and rest == 0)

                elif s2[j].isalpha():
                    if rest == 0 and i != m and s1[i].isalpha():
                        result = (
                            s1[i] == s2[j]
                            and dfs(i + 1, j + 1, 0, 0)
                        )
                    elif rest >= 1:
                        result = dfs(i, j + 1, 0, rest - 1)
                    else:
                        result = dfs(i, j + 1, 1, 1)

                else:
                    result = False
                    x, k = 0, j

                    while k < n and s2[k].isdigit():
                        x = x * 10 + int(s2[k])

                        if rest >= x:
                            if dfs(i, k + 1, 0, rest - x):
                                result = True
                                break
                        else:
                            if dfs(i, k + 1, 1, x - rest):
                                result = True
                                break

                        k += 1

            else:
                if i == m:
                    result = (j == n and rest == 0)

                elif s1[i].isalpha():
                    if rest == 0 and j != n and s2[j].isalpha():
                        result = (
                            s1[i] == s2[j]
                            and dfs(i + 1, j + 1, 0, 0)
                        )
                    elif rest >= 1:
                        result = dfs(i + 1, j, 1, rest - 1)
                    else:
                        result = dfs(i + 1, j, 0, 1)

                else:
                    result = False
                    x, k = 0, i

                    while k < m and s1[k].isdigit():
                        x = x * 10 + int(s1[k])

                        if rest >= x:
                            if dfs(k + 1, j, 1, rest - x):
                                result = True
                                break
                        else:
                            if dfs(k + 1, j, 0, x - rest):
                                result = True
                                break

                        k += 1

            memo[state] = result
            return result

        return dfs(0, 0, 0, 0)
