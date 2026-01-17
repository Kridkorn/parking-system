try:

    in_hour,in_min,out_hour,out_min = input('Enter your input : ').split()



    time_in = (int(in_hour)*60) + int(in_min)

    time_out = (int(out_hour)*60) + int(out_min)



    time_sum = time_out - time_in

    money = 0

    if int(in_hour) < 7 or time_in > 1380 or time_out > 1380 or int(out_hour) > 23  or time_out < time_in or int(in_min) < 0 or int(out_min) < 0 or int(in_min) > 60 or int(out_min) > 60 or time_sum > 960:

        print("Invalid Input")

    else:

        if time_sum <= 15:

            money = 0

        elif time_sum > 15:

            money = money + int(time_sum/60)*10

            

            if time_sum%60 != 0 and int(time_sum/60) == 3: 

                money = money + 20



            elif time_sum%60 != 0:

                money = money + 10

            time_sum = time_sum - 180

        

            if(time_sum >= 60):

                money = money + int(time_sum/60)*10

            time_sum = time_sum - 180

            if(time_sum > 0):



                money = 200

        print(money)    





except(ValueError,IndexError):

    print("Invalid Input")