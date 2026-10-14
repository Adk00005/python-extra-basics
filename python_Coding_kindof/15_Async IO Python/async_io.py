import time 
import asyncio
import requests

async def function1():
    URL = "https://instagram.com/favicon.ico"
    response = requests.get(URL)
    open("instagram.ico", "wb").write(response.content)
    print("func 1")
    return "Harry"


async def function2():
    URL = "https://instagram.com/favicon.ico"
    response = requests.get(URL)
    open("instagram2.ico", "wb").write(response.content)
    print("func 2")

async def function3():
    URL = "https://instagram.com/favicon.ico"
    response = requests.get(URL)
    open("instagram3.ico", "wb").write(response.content)
    print("func 3")

async def main():
    await function1()
    await function2()
    await function3()
    return 3
    L = await asyncio.gather(
        await function1(),
        await function2(),
        await function3()
    )
    print(L)
    # task = asyncio.create_task(function1())
    # # await function1()
    # await function2()
    # await function3() 
asyncio.run(main())