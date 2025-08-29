from fastapi import FastAPI
from pydantic import BaseModel
import re

app = FastAPI()

# Your details
FULL_NAME = "john_doe"
DOB = "17091999"
EMAIL = "john@xyz.com"
ROLL_NUMBER = "ABCD123"

class InputData(BaseModel):
    data: list[str]

@app.post("/bfhl")
async def bfhl_endpoint(input_data: InputData):
    try:
        data = input_data.data

        even_numbers, odd_numbers, alphabets, special_chars = [], [], [], []
        sum_numbers = 0
        concat_alpha = []

        for item in data:
            # Check numbers
            if item.isdigit():
                num = int(item)
                sum_numbers += num
                if num % 2 == 0:
                    even_numbers.append(item)
                else:
                    odd_numbers.append(item)
            # Check alphabets
            elif re.match("^[a-zA-Z]+$", item):
                alphabets.append(item.upper())
                concat_alpha.append(item)
            else:
                special_chars.append(item)

        # Build concatenation string
        concat_string = ""
        combined = "".join(concat_alpha)[::-1]
        for i, ch in enumerate(combined):
            concat_string += ch.upper() if i % 2 == 0 else ch.lower()

        return {
            "is_success": True,
            "user_id": f"{FULL_NAME.lower()}_{DOB}",
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_chars,
            "sum": str(sum_numbers),
            "concat_string": concat_string
        }

    except Exception as e:
        return {"is_success": False, "error": str(e)}