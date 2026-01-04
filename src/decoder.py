
def arabic_to_english_digits(text):
    arabic = "٠١٢٣٤٥٦٧٨٩"
    english = "0123456789"
    for a, e in zip(arabic, english):
        text = text.replace(a, e)
    return text


def decode(n):
    s = str(n)

    if n == 10:
        return s + s
    
    if len(s) == 2 and s[0] == s[1]:
        return s + s

    if n % 18 == 0:
        return s + s

  # TODO: there is still a rule that has not been implemented


print("Chemical Sequence Decoder")

while True:
    user_input = input("Enter input value: ")

    if user_input.lower() == "exit":
        break

    user_input = arabic_to_english_digits(user_input)

    try:
        n = int(float(user_input))   
    except ValueError:
        print("Error: please enter a valid number\n")
        continue

    output = decode(n)
    print("Output:", output, "\n")
