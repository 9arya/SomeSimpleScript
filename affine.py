#MIT License
#
#Copyright (c) 2026 9arya
import invers_modulo
import string
import sys
import math
char=string.ascii_lowercase
def get_key():
    k1, k2=None, None
    while True:
      try:
          k1=int(input("first key:").strip())
          k1=k1%26
          if math.gcd(k1, 26) != 1:
            print("Sorry the key not valid, Can you pick another one?")
          else:
            break
      except ValueError:
        print("it\'s not a valid numbers")
    while True:
      try:
          k2=int(input("second key:").strip())
          if k2 > 25:
            k2=k2%26
            break
          else:
            break
      except ValueError:
        print("Sorry that's not a valid number")
    return k1, k2
def encrypt(a: str, b: int, c: int):
  if type(a) != str:
      return None
  if a in char:
      n=char.index(a)
      m=(n*b+c)%26
      return char[m]
  else:
      return a
def decrypt(a: str, b: int, c: int):
    if type(a) != str:
        return None
    d = invers_modulo.main(b, 26)
    if a in char:
        n=char.index(a)
        m=(d*(n-c))%26 
        return char[m]
    else:return a
def main():
  #lets go
  cipher=""
  if len(sys.argv) < 4:
      x, y = get_key()
      msg = input("messages:").lower()
      mode = input("encrypt/decrypt:").lower().strip()
      if mode == "e" or mode == "en" or mode == "encrypt":
          for n in msg:
            cipher += encrypt(n, x, y)
      if mode == "decrypt" or mode == "d":
          for m in msg:
            cipher += decrypt(m, x, y)
  print(cipher)
if __name__=="__main__":
  main()
