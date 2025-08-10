from euriai import EuriaiClient

client = EuriaiClient(
    api_key="euri-a997d8d4819b7ee75aab8cf0e091660916566df7de292a10d7bb286fb86d593d",
    model="deepseek-r1-distill-llama-70b"
)

response = client.generate_completion(
    prompt="Write a short poem about a cat living in bangalore.",
    temperature=0.7,
    max_tokens=300
)

print(response)