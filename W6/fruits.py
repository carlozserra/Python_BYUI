def main():
        # Create and print a list named fruit.
        fruit_list = ["pear", "banana", "apple", "mango"]
        print(f"original: {fruit_list}")

        fruit_list.reverse()
        print(f"reversed:{fruit_list}")
        
        fruit_list.append("orange")
        print(f"orange:{fruit_list}")

        i = fruit_list.index("apple")
        fruit_list.insert(i, "cherry")
        print (f"with cherry: {fruit_list}")

        fruit_list.remove("banana")
        print(f"without banana:{fruit_list}")
        
        last = fruit_list.pop()
        print (f"popped: {last}, {fruit_list} ")

        fruit_list.sort()
        print (f"sorted:{fruit_list}")
        
        fruit_list.clear()
        print(f"cleared: {fruit_list}")

main()


