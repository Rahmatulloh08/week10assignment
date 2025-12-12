def process_donations(pledge_list):
    dy = {}
    for entry in pledge_list:
        part = entry.split(",")
        donor = part[0].strip()
        cause = part[1].strip()
        amount = int(part[2].strip())
        tup = (donor, amount)
        if cause not in dy:
            dy[cause] = []
        dy[cause].append(tup)
    return dy

def print_fund_totals(charity_dict):
    for cause in charity_dict:
        total = 0
        for donation in charity_dict[cause]:
            total += donation[1]  # just add the amount
        print(f"{cause}: ${total} total")

pledge_list = [
    "Alice,Animals,50",
    "Bob,Environment,100",
    "Charlie,Animals,25",
    "David,Education,200",
    "Eve,Environment,50",
    "Frank,Education,75"
]
print_fund_totals(process_donations(pledge_list))
