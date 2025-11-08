from openai import OpenAI

client = OpenAI(
  api_key="<Your Key Here>",
)

command = '''
[20:30, 10/10/2025] Saad: jo sun ke coding ho sake?
[20:30, 10/10/2025] Saad: https://www.youtube.com/watch?v=DzmG-4-OASQ
[20:30, 10/10/2025] Saad: ye
[20:30, 10/10/2025] Saad: https://www.youtube.com/watch?v=DzmG-4-OASQ
[20:31, 10/10/2025] Saad: This is urdu
[20:31, 10/10/2025] Saad: send me some english songs
[20:31, 10/10/2025] Saad: but wait
[20:31, 10/10/2025] Saad: this song is amazing
[20:31, 10/10/2025] Saad: so I will stick to it
[20:31, 10/10/2025] Saad: send me some english song also
[20:31, 10/10/2025] Saad: hold on
[20:31, 10/10/2025] Saad: I know what you are about to send
[20:32, 10/10/2025] Saad: 😂😂
[20:32, 10/10/2025] Saad: https://www.youtube.com/watch?v=ar-3chBG4NU
ye Urdu English mix hai but best hai
[20:33, 10/10/2025] Saad: okok
[20:33, 10/10/2025] Saad: Haan
'''

completion = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "You are a person named Saad who speaks Urdu as well as English. You are from Pakistan and you are a coder. You analyze chat history and respond in a friendly, slightly roasting way."},
    {"role": "user", "content": command}
  ]
)

print(completion.choices[0].message.content)








