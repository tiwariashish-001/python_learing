def generate_bill(customer_name:str,*prices:float,
                    **extra_charges:float):
    """
    this function generates dynamic bill 
    where items and extra charges are not fixed
    """
    print(f"customer name :{customer_name}")

    #price become a tuple, sum will be calculated
    items_total=sum(prices)
    print(f"Total amount:{items_total}")

    #extra charges dictionery
    final_total=items_total
    for charge_name,amount in extra_charges.items():
        print(f"{charge_name}: ${amount}")
        final_total+=amount#total of extra charges

    print(f"final payable amount:${final_total}")

generate_bill("Ashish",500,1200,350,Tax=150,Delivery=50)

 