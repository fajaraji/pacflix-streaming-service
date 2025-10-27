# %% import library
from tabulate import tabulate

# %% create data
data = {
    "Shandy": ["Basic Plan", 12, "shandy-2134"],
    "Cahya": ["Standard Plan", 24, "cahya-abcd"],
    "Ana": ["Premium Plan", 5, "ana-2f9g"],
    "Bagus": ["Basic Plan", 11, "bagus-9f92"]
}

benefit = {
    "Basic Plan" : [True, True, True, False, False, 1, "3rd party movie only", "Rp 120.000,-"],
    "Standard Plan" : [True, True, True, True, False, 2, "Basic Plan Content + Sports (F1, Football, Basketball)", "Rp 160.000,-"],
    "Premium Plan" : [True, True, True, True, True, 4, "Basic Plan + Standard Plan + PacFlix Original Series or Movies", "Rp 200.000,-"],
    "Services": ["Can Stream", "Can Download", "SD Quality", "HD Quality", "UHD Quality", "Number of Devices", "Contents", "Price"]
}
table_benefit = tabulate(benefit, headers="keys")

# %% create user class
class User:
    def __init__(self, username, duration_plan, current_plan):
        self.username = username
        self.duration_plan = duration_plan
        self.current_plan = current_plan
        
    def check_benefit(self):
        print(f"PacFlix Plan List\n")
        print(table_benefit)
    
    def check_plan(self, username):
        # check if username exists in data       
        username_found = False
        for key, value in data.items():
            if key == self.username:
                username_found = True
                current_plan = value[0]
                duration_plan = value[1]
                break    
        
        if username_found:
            print(f"Username: {self.username}")
            print(f"Duration Plan: {duration_plan} Months")
            print(f"Current Plan: {current_plan}\n")

            if current_plan == "Basic Plan":
                table = {
                    "Basic Plan" : [True, True, True, False, False, 1, "3rd party movie only", "Rp 120.000,-"],
                    "Services": ["Can Stream", "Can Download", "SD Quality", "HD Quality", "UHD Quality", "Number of Devices", "Contents", "Price"]
                }
                
                print(f"{current_plan} PacFlix Benefit List\n")
                print(tabulate(table, headers="keys"))
            
            elif current_plan == "Standard Plan":
                table = {
                    "Standard Plan" : [True, True, True, True, False, 2, "Basic Plan Content + Sports (F1, Football, Basketball)", "Rp 160.000,-"],
                    "Services": ["Can Stream", "Can Download", "SD Quality", "HD Quality", "UHD Quality", "Number of Devices", "Contents", "Price"]
                }

                print(f"{current_plan} PacFlix Benefit List\n")
                print(tabulate(table, headers="keys"))
            
            elif current_plan == "Premium Plan":
                table = {
                    "Premium Plan" : [True, True, True, True, True, 4, "Basic Plan + Standard Plan + PacFlix Original Series or Movies", "Rp 200.000,-"],
                    "Services": ["Can Stream", "Can Download", "SD Quality", "HD Quality", "UHD Quality", "Number of Devices", "Contents", "Price"]
                }

                print(f"{current_plan} PacFlix Benefit List")
                print(tabulate(table, headers="keys"))
            
            else:
                print("Plan tidak ada di PacFlix")
        else:
            print("Username not found.")
                

    def upgrade_plan(self, username, current_plan, new_plan):
        # avoid downgrade plan
        if (current_plan == "Premium Plan" and new_plan in ["Basic Plan", "Standard Plan"]) or (current_plan == "Standard Plan" and new_plan == "Basic Plan"):
            print("Downgrade plan is not allowed.")
            return
        
        if new_plan != self.current_plan:
            if self.duration_plan >= 12:
                if new_plan == "Basic Plan":
                    plan_price = 120_000
                    discount = 0.5
                    final_price = plan_price - (plan_price * 0.5)
                    print(f"Price to pay after {int(discount*100)}% discount is Rp{int(final_price)}")
                elif new_plan == "Standard Plan":
                    plan_price = 160_000
                    discount = 0.5
                    final_price = plan_price - (plan_price * 0.5)
                    print(f"Price to pay after {int(discount*100)}% discount is Rp{int(final_price)}")
                elif new_plan == "Premium Plan":
                    plan_price = 200_000
                    discount = 0.5
                    final_price = plan_price - (plan_price * 0.5)
                    print(f"Price to pay after {int(discount*100)}% discount is Rp{int(final_price)}")
                else:
                    print("Plan does not exist.")
            else:
                if new_plan == "Basic Plan":
                    plan_price = 120_000
                    print(f"Price to pay is Rp{int(plan_price)}")
                elif new_plan == "Standard Plan":
                    plan_price = 160_000
                    print(f"Price to pay is Rp{int(plan_price)}")
                elif new_plan == "Premium Plan":
                    plan_price = 200_000
                    print(f"Price to pay is Rp{int(plan_price)}")
                else:
                    print("Plan does not exist.")
        
# create object user
user_1 = User("Shandy", 12, "Basic Plan")
# check attribute in Class
user_1.username, user_1.duration_plan, user_1.current_plan

# %% test case 1 = user 1 wants to check all plan on PacFlix
user_1.check_benefit()

# %% test case 2 = user 1 wants to check current active plan on PacFlix
user_1.check_plan(user_1.username)

# %% test case 3 = user 1 wants to upgrade plan and is already subscribed for >12 months
user_1.upgrade_plan(user_1.username, user_1.current_plan, "Standard Plan")

# testing with another object
user_2 = User("Cahya", 6, "Standard Plan")

# %% test case 1 = user 2 wants to check all plan on PacFlix
user_2.check_benefit()

# %% test case 2 = user 2 wants to check current active plan on PacFlix
user_2.check_plan(user_2.username)

# %% test case 3 = user 2 wants to upgrade plan and is already subscribed for >12 months
user_2.upgrade_plan(user_2.username, user_2.current_plan, "Basic Plan")


# %% create new user class
class NewUser:
    def __init__(self, username):
        self.username = username
        
    def check_benefit(self):
        print(f"PacFlix Plan List")
        print(table_benefit)
    
    def pick_plan(self, new_plan, referral_code):
        # verify referral code
        referral_valid = False
        for value in data.values():
            if referral_code == value[2]:
                referral_valid = True
                break
                
        if new_plan == "Basic Plan":
            plan_price = 120_000
        elif new_plan == "Standard Plan":
            plan_price = 160_000
        elif new_plan == "Premium Plan":
            plan_price = 200_000
        else:
            print("Plan does not exist.")
            return

        if referral_valid:
            discount = 0.04
            final_price = plan_price - (plan_price * discount)
            print(f"Referral code {referral_code} valid. You get {int(discount*100)}% discount!")
            print(f"Price to pay after {int(discount*100)}% discount is Rp{int(final_price)}")
        else:
            print("Referral code invalid. No discount applied.")
            print(f"Price to pay is Rp{int(plan_price)}")


# %% test case 4 = new user Faizal wants to register on PacFlix and has a referral code from Bagus
new_user_1 = NewUser("Faizal")
new_user_1.pick_plan("Standard Plan", "bagus-9f92")
        
# %% test case 5 = new user Ijat wants to register on PacFlix and does not have a referral code
new_user_2 = NewUser("Ijat")
new_user_2.pick_plan("Premium Plan", "")

# %%
