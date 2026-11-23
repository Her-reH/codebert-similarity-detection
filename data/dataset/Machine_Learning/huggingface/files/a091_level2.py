def compute_gcd(a, b):
    divisor = 1
    while(divisor <= a and divisor <= b):
        if(a % divisor == 0 and b % divisor == 0):
            greatest_divisor = divisor
        divisor += 1
    return greatest_divisor

def count_common_divisors(a, b):
  gcd_value = compute_gcd(a, b)
  count = 0
  sqrt_gcd = int(gcd_value ** 0.5)
  i = 1
  while(i <= sqrt_gcd):
    if(gcd_value % i == 0):
      count += 2 
      if(i == gcd_value / i):
        count -= 1
    i += 1
  return count
