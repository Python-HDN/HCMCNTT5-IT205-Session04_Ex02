def main ():
    total_cost=0
    over_aim = 0
    for i in range (1,8):
        price_per_day = int (input (f"Nhập vào doanh thu ngày {i}: "))
        if price_per_day >= 5000000:
            over_aim += 1
        total_cost = total_cost + price_per_day
    print ("-- Báo cáo doanh thu tuần rikkei store")
    print ("Tổng doanh thu cả tuần: {}".format(total_cost))
    avg_price = total_cost / 7
    print ("Doanh thu trung bình mỗi ngày: {}".format(avg_price))
    print ("Số ngày vượt doanh thu (>= 5000000): {} ngày".format(over_aim))
if __name__ == "__main__":
    main()