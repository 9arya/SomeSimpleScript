#MIT License
#
#Copyright (c) 2026 9arya
import sys
import string
def main():
  a= string.ascii_letters
  c= string.ascii_lowercase[::-1] + string.ascii_uppercase[::-1]
  m=""
  if len(sys.argv) < 2:
      m=(input("Message:"))
  else:
    m= " ".join(sys.argv[1:])
  out=""
  for n in m:
    try:
        p = a.index(n)
        out += c[p]
    except ValueError:
      out += n
      continue
  print(out)
if __name__=="__main__":
  main()