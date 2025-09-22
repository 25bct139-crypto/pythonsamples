n=int(input("Enter the number of disks"))
def hanoi(n, source, target, auxiliary):
  if n==1:
    print(f"Move disk,from {source}to {target}")
    return
  hanoi(n-1, source, auxiliary, target)
  print(f"Move disk {n} from {source} to {target}")
  hanoi(n-1, auxiliary, target, source)
hanoi(n,'A','C','B')
