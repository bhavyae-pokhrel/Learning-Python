if __name__=="__main__":
    try:
        thisdict = {
            "brand": "Ford",
            "model": "Mustang",
            "year": 1964,
            "colors": ["red", "white", "blue"]
        }
        print(thisdict,len(thisdict))
        print(thisdict.keys(),thisdict.values()) #!all key and value in object --->list to convert

        print(thisdict.get("model"),thisdict["brand"]) #!get return None  other gives ERROR

        thisdict["colors"].append("black") # add in list
        thisdict["year"]=1965    # thisdict.update({"year": 1965})    #! update in dict
        thisdict['average']=7.9  # thisdict.update({"average": 7.9})  #! create new key pair

        del thisdict["model"]   #thisdict.pop("model")  #! delete key:value
        # thisdict.clear()                              #! clean dictionary

        thisdict.popitem() #! remove last key-pair


        [print("YES") if "model" in thisdict else print("No")] #! iterate the key

        #! loop the dictionary

        for x in thisdict: 
            print(x,thisdict[x])
        
        for key, value in thisdict.items(): # dict_items return ([(key,value)..])
            print(f"Key: {key}, Value: {value}")

        for index, (key, value) in enumerate(thisdict.items()): #! enumerate is used to iteration complex thing
            print(index,key,value)

        mydict = thisdict.copy()  # mydict = dict(thisdict)  #! shallowCopy(pass by reference)

    except Exception as e:
        print(f"Error {e}")

    else:
        print("Code Run Successfully")