# import requests

# def send_otp(mobile):
#     url = "https://control.msg91.com/api/v5/otp"
#     payload = {
#         "mobile": mobile,  # Must include country code, e.g., "91XXXXXXXXXX"
#         "template_id": "693c333d63d3635f1f085b14",  # Your MSG91 template ID
#         "authkey": "482694AvTHENVi693c31d6P1"
#     }
#     headers = {"Content-Type": "application/json"}
#     response = requests.post(url, json=payload, headers=headers)
#     return response.json()

# # Example usage
# mobile_number = "919099421188"  # include country code
# send_response = send_otp(mobile_number)
# print(send_response)


# def verify_otp(mobile, otp):
#     url = "https://control.msg91.com/api/v5/otp/verify"
#     payload = {
#         "mobile": mobile,
#         "otp": otp,  # OTP received on your phone
#         "authkey": "482694AvTHENVi693c31d6P1"
#     }
#     headers = {"Content-Type": "application/json"}
#     response = requests.post(url, json=payload, headers=headers)
#     return response.json()

# # Example usage
# user_otp = input("Enter OTP you received: ")
# verify_response = verify_otp(mobile_number, user_otp)
# print(verify_response)
import requests
import json

url = "https://cricauction.live/api/v7/auction/52473-756"

params = {
    "current_auction_player_id": "652578",
    "is_include_bid_calculation": "1",
    "web": "view_auction-web_entry"
}

headers = {
    "Accept": "application/json",
    "Authorization": "Bearer YOUR_TOKEN_HERE",
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://cricauction.live/auctions/",
    "Origin": "https://cricauction.live",
    "Cookie": "ext_name=ojplmecpdpgccookcobabopnaifgidhf; XSRF-TOKEN=eyJpdiI6IjBTTmpqT0JxWmhFcStWSEdFaE5NUEE9PSIsInZhbHVlIjoib3FDY3hxVFNPME5FVi92b3JLdnNvZ2ptMGIrM296dVdhZm5LeTFiVVlLbnFmMnZnd3pIcUI3YjFhVWNiRWZzTUlJMjVjaWdPSjFRbXhTM2Jsd0FmMCsycjZMTVVSaE9VSjU4cXNpbzE1cDQyY1RSOUdXeERUSkppRlA2cDBlV2IiLCJtYWMiOiI2ZDcxNzk5NjFmNGQ1Y2FmMDc1ZTc3MDcyMjFkZThkNzUzYjE3N2ZiOTQ5YWE4MTM2NGJhMDdlNWM2NGViNmY5IiwidGFnIjoiIn0%3D; cricauction_session=eyJpdiI6IjUyYkdyNWN2ZjAvNjVRTXZwUkw3QWc9PSIsInZhbHVlIjoiQWxWWklPdHdJdTBMM0ZXNWoyeEgxSzIzRTNoWTlvWTQ2R3QyRXZENy9abkhURnZTNmw5TDRGTGsrM0hSa2VnY3pCa1VteUU4SStpbFRDYjBXdi9ObjdaU2Mya1Q2N3hKZTB1OTZZemluamtmQlowZ3ZFekhIZmlVT0p6SUY2SFQiLCJtYWMiOiIzM2ZhOThjMjFjMTkzYWUxOTM3NjIzZDVlMDE0YzcyODNmOWViNmI0YWNjNTg2ZGEwODU3MmQwMDgzODFmZDQ4IiwidGFnIjoiIn0%3D"
}

response = requests.get(url, headers=headers, params=params)

print("Status Code:", response.status_code)

if response.status_code == 200:
    try:
        data = response.json()

        # ✅ Save to JSON file
        with open("auction_data.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

        print("✅ Data successfully saved to auction_data.json")

    except Exception as e:
        print("❌ JSON parse error:", e)
else:
    print("❌ Failed to fetch data")
    print(response.text)