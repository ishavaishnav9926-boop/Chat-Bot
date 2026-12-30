import dotenv
import os
from openai import OpenAI
import tiktoken
#from transformers import AutoTokenizer

dotenv.load_dotenv()

print(os.getenv('GROQ_API_KEY'))

class chat_Bot:
    def __init__ (self):
        self.Llm = OpenAI(
            api_key=os.getenv('GROQ_API_KEY'),
            base_url='https://api.groq.com/openai/v1'
        )

        self.messages = [{
            'role': 'system',
            'content': '''Your name is neon. 
            give your introduct before first message. 
            Give shart and useful answers.'''
        }]

        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0

    def chat_bot(self, inputMessage):
        self.messages.append({
            'role': 'user',
            'content': inputMessage
        })
        response = self.Llm.chat.completions.create(model='openai/gpt-oss-20b',
                                            messages= self.messages
                                            )

        answer = response.choices[0].message.content
        self.total_tokens = self.total_tokens + response.usage.total_tokens
        self.input_tokens = self.input_tokens + response.usage.prompt_tokens
        self.output_tokens = self.total_tokens + response.usage.completion_tokens
        self.messages.append({
                                    'role': 'assistant',
                                    'content': answer
                    })
        return answer


    def chat(self):
        encoding = tiktoken.get_encoding('cl100k_base')
        # encoding = AutoTokenizer.from_pretrained('meta-llama/Llama-3.1-8B')
        while True:
            user_input = input(
                "What you want to ask? enter 'q' to terminate the chat: ").strip().lower()
            if user_input == 'q':
                print("Thanks!")
                break
            token_count = len(encoding.encode(user_input))
            print(token_count)
            if token_count > 10:
                print("Prompt token limit is exceed. try again!")
                continue

            answer = self.chat_bot(user_input)
            print(answer)

    def report(self):
        for message in self.messages:
           print(message)
        print(f'Total Token Consumed: {self.total_tokens}')
        input_tokens_price = self.input_tokens * 0.05
        output_tokens_price = self.output_tokens * 0.08
        total_tokens_charges = input_tokens_price + output_tokens_price
        print(f'Total Chargeable Amount is ${total_tokens_charges / 1_000_000}')
    
def main():
     bot = chat_Bot()
     bot.chat()
     bot.report()
     
if __name__ == "__main__":
    main()


#Notes
""" Open AI Input format
            model='openai/gpt-oss-20b', # diffenrent types of model available in Open Ai 
                messages=[ # message is pass in array format because multiple messages can pass in one go
                    {
                        role': 'user',
                        'content': messages
                    }
                ],
                temperature = 1, #less temperature more deterministic and less variance and similiar responses and more temprature more variation and creativitity in response temprature value lies between 0 - 2
                top_p = 1, #work similarly like temprature but it is rarely used
                max_completion_token = 2048, # the llm model gives us response of max 2048 token/word not more that of this
                reasoning_efforts = "medium",
                stream = True # response is generate piece by piece like chatgpt, grok etc without streaming once full response is generated then send to user

"""
# response.choices[0].message.role this returns role . There are three role 1. user(question ask by us),2. assisstant(response send by llm), 3. System (sppecified the llm like give simple, short answer)
