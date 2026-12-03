def otp_value_v1(seed, counter, mod):
    if counter == 0:
        return 1 % mod

    half = otp_value_v1(seed, counter // 2, mod)
    result = half * half % mod

    if counter % 2 == 1:
        result = result * (seed % mod) % mod

    return result


def otp_value_v2(seed, counter, mod):
    result = 1 % mod
    base = seed % mod

    while counter > 0:
        if counter % 2 == 1:
            result = result * base % mod
        base = base * base % mod
        counter = counter // 2

    return result


def otp_message(seed, counter, mod):
    if counter < 0:
        return "Bộ đếm không hợp lệ."
    if mod < 1 or mod > 1000000:
        return "Cấu hình thiết bị không hợp lệ."

    code = otp_value_v2(seed, counter, mod)
    return f"Mã xác thực lần {counter}: {code:06d}"


if __name__ == "__main__":
    print(otp_message(7, 3, 1000000))
    print(otp_message(7, 0, 1000000))
    print(otp_message(7, -1, 1000000))