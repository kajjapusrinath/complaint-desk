from desk.models import Complaint

good = Complaint(

    complaint_id="C101", customer_id="SB1001", CHANNEL="app",  text="Please block my card now"

)

print(good)

bad = Complaint(

complaint_id="C101", customer_id="1002", CHANNEL="fax", text="help"

)

print(bad)