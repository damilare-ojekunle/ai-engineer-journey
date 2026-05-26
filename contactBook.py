contacts = [
       {"name": "Alice", "phone": "555-1234", "email": "alice@example.com"},
    ]
def search_by_name(name):
     for contact in contacts:
          if contact['name'].lower() == name.lower():
              return contact   
     return None

def delete_contact(name):
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            contacts.remove(contact)
            return f"{name} deleted successfully"
    return "Contact not found"

def update_contact(name):
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            print("Contact found")
            new_name = contact['name']
            new_phone = contact['phone']
            new_email = contact['email']
            if new_name:
                contact['name'] = new_name
            if new_phone:
                contact["phone"] = new_phone
            if new_email:
                contact['email'] = new_email
            return "contact updated successfully"
    return "contact not found"
        
def contact():
    # Add Contact (name,phone ,email)
    # 1. Add contact (name, phone, email)
    
    name = input("Enter your name: ")
    phone = input("Enter your phone number: ")
    email  = input ("Enter your email: ")
    new_contact  = {
        "name":name,
        "phone":phone,
        "email":email
    }
    contacts.append(new_contact)
    print(contacts)

    # 2. View all contacts (formatted as table)
    
    print(f"{'Name':<10} {'Phone':<10} {'Email':<15}")
    print("-" * 32)
    for contact in contacts:
        print(f"{contact['name']:<10} {contact['phone']:<10} {contact['email']:<15}")

    # 3. Search by name (case-insensitive)
    # search = input("Enter your search i.e search by name: ")
    # result =  search_by_name(search)
    # print(result)
    

    # 4. Delete contact  
    # remove_contact = input("Enter your name to delete: ")
    # result = delete_contact(remove_contact)
    # print(result)

    # 5. Update contact
    updateContact = input("Enter the name: ")
    result  = update_contact(updateContact)
    print(result)
    
    # print(contacts)






    

contact()


