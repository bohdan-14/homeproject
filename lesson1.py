#УРОК 1
# import os
# from dotenv import load_dotenv
# load_dotenv()
# password = os.getenv('MY_NAME')
# if password:
#     print(f'Привет {password}')

# УРОК 2
# def add_numbers(a:int, b:int) -> int:
#     return a + b
# result = add_numbers(a=int(input('Input first number')), b=int(input('Input second number')))
# print(result)


# УРОК 3
# import anthropic
# import os
# from dotenv import load_dotenv
#
# load_dotenv()
# API = os.getenv('ANTHROPIC_API_KEY')
#
# client = anthropic.Anthropic(api_key=API)
#
# history = []
#
# while True:
#     user_input = input('Your request')
#
#     history.append({
#         'role': 'user',
#         'content': user_input
#     })
#
#
#     try:
#          response = client.messages.create(
#              model='claude-opus-5',
#              max_tokens=1024,
#              system='я пишу тебя в pycharm. Твоя задача просто отвечать на мои запросы.',
#              messages=history
#          )
#     except Exception as e:
#         print(f'Ошибка запроса:{e}')
#         continue
#
#     assistant_reply= ''
#     for block in response.content:
#        if block.type == 'text':
#            assistant_reply = block.text
#            print(f'Claude: {assistant_reply}')
#
#     history.append({
#         'role': 'assistant',
#         'content': assistant_reply
#     })


# УРОК 4
# def divide(a: int, b: int) -> float:
#     try:
#         return a / b
#     except Exception as e:
#         print(f'Ошибка: {e}')
#         return 0
#
# print(divide(5, 2))
# print(divide(5, 0))



# # УРОК 5
# def read_file(filename: str) -> str:
#     try:
#         with open(filename, 'r') as f:
#             text = f.read()
#             return text
#     except Exception as e:
#         (print(f'Ошибка:{e}'))
#         return ''
#
#
# # УРОК 6
# if __name__ == '__main__':
#      result1 = read_file('test.txt')
#      print(f"Результат 1: '{result1}'")



