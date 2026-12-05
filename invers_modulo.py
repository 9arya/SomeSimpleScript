#MIT License
#
#Copyright (c) 2026 9arya
#This function is importable
import math
def main(a=None, b=None):
  if a != None and b != None:
    if type(a) != int and type(b) != int or type(b) != int or type(a) != int:
      return
    if math.gcd(a, b) != 1:
      return None
    c = 0
    while True:
      c += 1
      if (c*a)%b == 1:
        print(c)
        return
  print("a mod b")
  try:
      a = int(input("a=").strip())
      b = int(input("b=").strip())
  except Exception:
    print("sorry there's a bug")
    return
  c = 0
  if math.gcd(a, b) != 1:
    print("sorry thers's no have invers")
    return
  while True:
    c+=1
    if (c*a)%b == 1:
      print(c)
      return

if __name__=="__main__":
  main()