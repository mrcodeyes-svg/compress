#the things we are working with
bits = ['a','a','a', 'a', 'a', 'b', 'b', 'b', 'b','a']
file = input("what is your file path if one is not provided the program will go into test mode ").strip()
new_bits = []

#check if the file path is not empty
if file != "":
    #open the file
    with open(file, 'r') as f:
        #loop through the file
        for i in f:
            #make new_bits append i
            new_bits.append(list(i.strip('\n')))
            #make a list called new so new_bits can copy it
            new = []
            for sub in new_bits:
                for item in sub:
                    new.append(item)
    bits = new

#the function that gives us new items
def gen_items(end = int):
    item = bits[end]
    if item == '{[ENDLINE]':
        return 'bad'
    else:
        return item
    
#define all the vars that we use
pos = []
final_list = []
item = bits[0]
bits.append("{[ENDLINE]")
rvalue = True #means reset value
start = 0
end = 0
singles = ['!']
singles_mulit = False
#the loop to compress them all
for i in range(len(bits)):
    if rvalue:
        #make start into i and set rvalue to false
        if start != 0:
            start = i - 1
        else:
            start = i
        rvalue = False
        #check if bits[i] and item are not the same
    if bits[i] != item:
        #make end i - 1 because if it's i then it will do the newest item we picked up
        end = i - 1
        #we clear pos because there can be thing in it that we don't and want we can add start to it
        pos.clear()
        #a check to see if start is the same as end
        if start != end:
            #append end and start to it so we know where to start to put the items when we uncommporess it
            pos.append(start)
            pos.append(end)
            #get new items using end
            res = gen_items(end + 1)
            #add to the final list
            final_list.append([bits[end], pos.copy()])
        #if the check fails then we append it to singles
        else:
            singles.append(bits[end])

        #check if we got anything new
        if res == 'bad':
            break
        else:
            item = res
            rvalue = True

#see if the user wants to save the file
save = input("do you want to save [y/n] ")

if save == 'y':
    name = input("what is the file name ")
    with open(f"./{name}.cmps", 'w') as f:
        f.write(str(final_list))

