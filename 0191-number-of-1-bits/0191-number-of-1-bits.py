
class Solution(object):
    def hammingWeight(self, n):
        binary = ""
        setcount = 0

        while n > 0:
            rem = n % 2
            binary = str(rem) + binary

            if rem == 1:
                setcount += 1

            n = n // 2

        return setcount




        