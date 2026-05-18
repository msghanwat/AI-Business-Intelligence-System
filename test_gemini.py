from google import genai

client = genai.Client(api_key="AIzaSyDPqhIlChVCpw1yh4BsymbLVx9XuR1qA94")

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Explain artificial intelligence in simple words"
)

print(response.text)