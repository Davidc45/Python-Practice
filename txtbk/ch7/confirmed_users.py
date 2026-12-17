#start with users that need to be verified and an empty list to hold confirmed users
unconfirmed_users = ['alice', 'bryan', 'candace']
confirmed_users = []

#verify each user until there are no more unconfirmed users. 
# move each verified user into the list of confirmed users. 

while unconfirmed_users:
    current_user = unconfirmed_users.pop()
    print(f"Verifying user: {current_user}")
    confirmed_users.append(current_user)

print(f"The following users have been confirmed: ")
for user in confirmed_users:
    print(user.title())