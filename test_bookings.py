import requests

def test_create_and_get_booking(api_url):
    # 1. CREATE a new booking (POST)
    booking_payload = {
        "firstname": "Razor",
        "lastname": "Hunt",
        "totalprice": 250,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        },
        "additionalneeds": "Breakfast"
    }
    create_res = requests.post(f"{api_url}/booking", json=booking_payload)
    assert create_res.status_code == 200

    booking_id = create_res.json()["bookingid"]
    print(f"\nCreated Booking ID: {booking_id}")

    # 2. READ the created booking (GET)
    get_res = requests.get(f"{api_url}/booking/{booking_id}")
    assert get_res.status_code == 200
    assert get_res.json()["firstname"] == "Razor"
    assert get_res.json()["totalprice"] == 250

def test_update_and_delete_booking(api_url, auth_token):
    # 1. Create a booking first so we have a fresh ID to modify & delete
    initial_payload = {
        "firstname": "Razor",
        "lastname": "Hunt",
        "totalprice": 250,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        },
        "additionalneeds": "Breakfast"
    }
    booking_id = requests.post(f"{api_url}/booking", json=initial_payload).json()["bookingid"]

    # Pass the auth token inside the Cookie header (required by Restful-Booker)
    auth_headers = {"Cookie": f"token={auth_token}"}

    # 2. UPDATE the booking (PUT)
    updated_payload = {
        "firstname": "Razor",
        "lastname": "Hunt",
        "totalprice": 400,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-28"
        },
        "additionalneeds": "Airport Pickup"
    }
    put_res = requests.put(f"{api_url}/booking/{booking_id}", json=updated_payload, headers=auth_headers)
    assert put_res.status_code == 200
    assert put_res.json()["totalprice"] == 400
    assert put_res.json()["additionalneeds"] == "Airport Pickup"
    print(f"\nUpdated Booking {booking_id} price to {put_res.json()['totalprice']}")

    # 3. DELETE the booking (DELETE)
    del_res = requests.delete(f"{api_url}/booking/{booking_id}", headers=auth_headers)
    assert del_res.status_code == 201

    # 4. VERIFY it no longer exists (GET should return 404 Not Found)
    verify_res = requests.get(f"{api_url}/booking/{booking_id}")
    assert verify_res.status_code == 404
    print(f"Verified Booking {booking_id} deleted (Status: {verify_res.status_code})")

