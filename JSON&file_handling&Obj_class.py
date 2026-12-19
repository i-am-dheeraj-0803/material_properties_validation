# book={}
# book['Tom']={'name':'Tom','address':'63-2-106/1, indira colony','phone':2356624586}
# book['Bob']={'name':"Bob",'address':'1 neither land','phone':5326555758}
# print(book)
# import json
# s=json.dumps(book)
# print(s)
# with open('C:\\Users\\SAI DHEERAJ\\OneDrive\\Documents\\CodeGradPythonPrograms\\Python Dec 2k23\\book.txt',"w")as f:
#    f.write(s)



"""read and write """

# f=open("C:\\Users\\SAI DHEERAJ\\OneDrive\\Documents\\CodeGradPythonPrograms\\Python Dec 2k23\\read.txt",'w')
# f.write("this is read file")
# f.close()

# f=open("C:\\Users\\SAI DHEERAJ\\OneDrive\\Documents\\CodeGradPythonPrograms\\Python Dec 2k23\\read.txt",'r')
# print(f.read())
# f.close()

# f=open("C:\\Users\\SAI DHEERAJ\\OneDrive\\Documents\\CodeGradPythonPrograms\\Python Dec 2k23\\read1.txt",'w+')
# f.write("this is new file")
# f.close()

# c=open("C:\\Users\\SAI DHEERAJ\\OneDrive\\Documents\\CodeGradPythonPrograms\\Python Dec 2k23\\read1.txt",'a')
# c.write("\tThis is 24 file")
# f.close()

a=open("C:\\Users\\SAI DHEERAJ\\OneDrive\\Documents\\CodeGradPythonPrograms\\Python Dec 2k23\\poem.txt",'w+')
a.writelines('''Two roads diverged in a yellow wood,
And sorry I could not travel both
And be one traveler, long I stood
And looked down one as far as I could
To where it bent in the undergrowth;

Then took the other, as just as fair,
And having perhaps the better claim,
Because it was grassy and wanted wear;
Though as for that the passing there
Had worn them really about the same,

And both that morning equally lay
In leaves no step had trodden black.
Oh, I kept the first for another day!
Yet knowing how way leads on to way,
I doubted if I should ever come back.

I shall be telling this with a sigh
Somewhere ages and ages hence:
Two roads diverged in a wood, and I—
I took the one less traveled by,
And that has made all the difference.''')


# a.close()
# a=open("C:\\Users\\SAI DHEERAJ\\OneDrive\\Documents\\CodeGradPythonPrograms\\Python Dec 2k23\\poem.txt",'w')
# for word in a:
#    count=0
#    s=word.split(" ")
#    for b in s:
#       count+=1
#    a.write("Word count: ",count,)



# a=input()
# b=input()
# try:
#    c=(a)/int(b)
# except Exception as e:
#    print(type(e).__name__)
#    c=None

# print("Value of c is: ",c)



# class Employee:
#    def __init__(self,name,id):
#       self.name=name
#       self.id=id
#    def print_val(self):
#       print(f"Emp name is {self.name},Emp id is {self.id}")
# name=input("Enter emp name: ")   
# id=int(input("Enter emp ID: "))
# gem=Employee(name,id)
# gem.print_val()
# del gem.id
# try:
#    print(gem.id)
# except Exception as s:
#    print(s)

# del gem
# try:
#    gem.print_val
# except NameError:
#    print("gem is not defined")


