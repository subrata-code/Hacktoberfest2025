import qrcode

def generate_upi_qr(upi_id, name, amount):
    # Create the UPI payment URL
    upi_link = f"upi://pay?pa={upi_id}&pn={name}&am={amount}&cu=INR"
    
    # Generate the QR code
    qr = qrcode.make(upi_link)
    
    # Save the QR code as an image
    file_name = f"upi_qr_{amount}.png"
    qr.save(file_name)
    
    print(f"✅ QR Code generated successfully: {file_name}")
    print(f"📱 Scan this QR to pay ₹{amount} to {name} ({upi_id})")

if __name__ == "__main__":
    upi_id = "sample@oksbi"   # Your UPI ID
    name = "Sample User"      # Display name
    try:
        amount = float(input("Enter amount (₹): "))
        generate_upi_qr(upi_id, name, amount)
    except ValueError:
        print("❌ Please enter a valid numeric amount.")
