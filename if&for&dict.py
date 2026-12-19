# indian=["samosa", "panipuri"]
# chainese=["noodle","egg role"]
# usa=["custard","salad"]

# dish=input("enter dish name: ")
# if(dish in indian):
#    print("indian dish")
# elif(dish in chainese):
#    print("chainese dish")
# elif(dish in usa):
#    print("usa dish")
# else:
#    print("out of my knowledge")

# for i in range(1,11,2):
#    print(i)

# expense=[2020,2013,2500,3600,3200]
# total=0
# for i in range(len(expense)):
#    print("Month",i+1,"expense is",expense[i])
#    total+=expense[i]
   
# print(total)

# for i in range(1,6):
#    if(i%2==0):
#       continue
   
#    print(i*i)


# inp=int(input("Enter how many Km you have runned"))

# for i in range(1,5):
#    user=input("Are you tired? ")
#    if user=='yes':
#       print("you didn't finish the race")
   
#    else:
#       continue
#    i+=1

# print("Congratulation")
   
   
   
# for i in range(1,101):
#    for j in range(1,10):
#       mult=i*j
#       print(i,"*",j,"=",mult)
      
#    print()

# book={}
# book['bob']={'name':'bob','address':'1 new street','phone':9845622}

# population={'china':143,'india':136,'USA':32,"Pakistan":21}
# print(population['china'])

# inp=input("enter your query: ")
# if(inp=='print'):
#    for i in population:
#       print(i,"==>",population[i])
#    print()
# elif(inp=='add'):
#    country=input("Input country name: ")
#    if(country in population):
#       print("Country exists")
#    else:
#       janaba=int(input("enter population: "))
#       population[country]=janaba
# elif(inp=='remove'):
#    user_inp=input("Enter country name to remove: ")
#    if(user_inp in population):
#       population.pop(user_inp)
#       for i in population:
#          print(i,"==>",population[i])
#       print()
#    else:
#       print("country doesn't exist")
# elif(inp=='query'):
#    user_inp=input("Enter country name: ")
#    if(user_inp in population):
#       print(population[user_inp])
#    else:
#       print("country not exist")
# print(population)



# user_inp=input("Enter you query: ")
# if(user_inp=="add"):
#    stock_ticket=input("Enter stock ticket: ")
#    price=[]
#    price.append(int(input("Enter stock price: ")))
#    if(stock_ticket not in stocks):
#       stocks[stock_ticket]=price
# for i in stocks:
#    avg=0
#    for j in range(3):
#       avg+=(stocks[i][j])
#    print(i,"==>",stocks[i],"==> avg: ",round(avg/3,2))


# stocks={'info':[600,630,620],'ril':[1430,1490,1567],'mtl':[234,180,160]}

# def print_in(stocks):
#    avg=0
#    for i in stocks:
#       for j in stocks[i]:
#          avg+=j
#       print(i,"==>",stocks[i],"==> avg: ",round(avg/3,2))
#       avg=0
# def add(stocks):
#    stock_ticker=input("enter stock ticker: ")
#    # price1=int(input("How many prices you want to enter: "))
#    price=int(input("enter stock price: "))
#    if(stock_ticker in stocks):
#       stocks[stock_ticker].append(price)
#       print(stocks)
#    else:
#       stocks[stock_ticker]=[price]
#       # stocks[stock_ticker].append(price)
#       print_in(stocks)
      
      
# print_in(stocks)
# add(stocks)
# print(stocks.items())

# import math
# def circle_calc(radius,pi):
#    area=pi*(radius**2)
#    circumferance=2*pi*radius
#    diameter=2*radius
#    print("Area of circle:",area)
#    print("Circumferance of circle is: ",circumferance)
#    print("Diameter of circle is: ",diameter)   
# def main():  
#    radius=int(input("Enter radius: "))
#    pi=round(math.pi,2)
#    circle_calc(radius,pi)

# if __name__=="__main__":
#    main()


# Fibnacci series

def fibnacci(n):
   first=0
   second=1
   if(n<1):
      print(0)
   else:
      print(first)
      print(second)
      for i in range(2,n):
         next=first+second
         print(next)
         first=second
         second=next
if __name__=='__main__':
   n=int(input("Enter Number"))
   fibnacci(n)
   
   