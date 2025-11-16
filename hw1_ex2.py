def user_transactions(name_file):
    users_data = {}
    with open(name_file, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            parts = line.split(' - ')
            user = parts[0].strip('"')
            data = parts[1].split(': ')
            bill = int(data[0])
            operation = data[1]

            amount = float(operation[1:])
            if operation.startswith('-'):
                amount = -amount

            if user not in users_data:
                users_data[user] = {}

            if bill not in users_data[user]:
                users_data[user][bill] = 0
            users_data[user][bill] += amount

    for user, bills in users_data.items():
        bill_list = []
        for bill_num, balance in bills.items():
            bill_inf = f"{bill_num}: {balance}"
            bill_list.append(bill_inf)
        bills_str = ', '.join(bill_list)
        print(f'"{user}" - {bills_str}')
