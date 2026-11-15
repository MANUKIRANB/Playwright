with open("write.txt","r") as reader:
    content = reader.readlines()
    print(content)

    reversed(content)
    print(reversed(content))
    with open("write.txt","w") as writer:
        for i in reversed(content):
            writer.write(i)


