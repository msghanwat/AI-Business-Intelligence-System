from google import genai

client = genai.Client(api_key="AIzaSyDPqhIlChVCpw1yh4BsymbLVx9XuR1qA94")

models = client.models.list()

for m in models:
    print(m.name)