#!/usr/bin/env python3



num = input("Give me a number: 42 \n This number is decimal \n :")
try:
                        num = float(num)
                        
                        if num.is_integer():
                            print(f"This number is an integer.")
                        else:
                                                print(f"This number is a decimal.")
                                                
except ValueError:
                        print("This is not a valid number.")


    

