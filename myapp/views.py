import datetime
import json
import random
import os
import base64
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from myapp.models import *

# --- BLOCKCHAIN SETUP (Ganache) ---
from web3 import Web3, HTTPProvider

# Connect to local Ganache blockchain
blockchain_address = 'http://127.0.0.1:7545'
web3 = Web3(HTTPProvider(blockchain_address))
web3.eth.defaultAccount = web3.eth.accounts[0]

# Path to the compiled contract JSON
# This automatically finds the file inside scrapnet_project/truffle/build/contracts/
compiled_contract_path = os.path.join(settings.BASE_DIR, 'truffle', 'build', 'contracts', 'echowheelex.json')
deployed_contract_address = web3.eth.accounts[0] # Placeholder until dynamic loading

# --- COMMON VIEWS ---

def loginn(request):
    return render(request, "loginindex.html")

def login_post(request):
    usernam = request.POST.get('textfield')
    passwor = request.POST.get('textfield2')
    res = Login.objects.filter(username=usernam, password=passwor)
    
    if res.exists():
        res2 = res[0]
        request.session['lid'] = res2.id
        if res2.type == 'admin':
            return redirect('/admin_home/')
        elif res2.type == 'rto':
            return redirect('/rto_home/')
        elif res2.type == 'police':
            return redirect('/police_home/')
        elif res2.type == 'scrapdealer':
            return redirect('/scrapdealer_home/')
        else:
            return HttpResponse("<script>alert('Login Successful');window.location='/login/'</script>")
    else:
        return HttpResponse("<script>alert('Invalid username or password');window.location='/login/'</script>")

def admin_home(request):
    return render(request, "admin/admin_index.html")

def admin_change_password(request):
    return render(request, "admin/CHANGE PASSWORD.html")

def admin_change_password_post(request):
    currentpassword = request.POST.get('textfield')
    newpassword = request.POST.get('textfield2')
    confirmpassword = request.POST.get('textfield3')
    obj = Login.objects.get(id=request.session['lid'])
    
    if currentpassword == obj.password:
        if confirmpassword == newpassword:
            obj.password = newpassword
            obj.save()
            return HttpResponse("<script>alert('Change password Successful');window.location='/login/'</script>")
    return HttpResponse("<script>alert('Invalid password');window.location='/change_password/'</script>")

# --- POLICE MANAGEMENT (Admin Side) ---

def add_police(request):
    if request.method == 'POST':
        # Matching names from HTML
        siname = request.POST.get('siname')
        mobileno = request.POST.get('mobileno')
        email = request.POST.get('email')
        stationname = request.POST.get('stationname')
        state = request.POST.get('state')
        district = request.POST.get('district')
        taluk = request.POST.get('taluk')
        village = request.POST.get('village')
        post = request.POST.get('post')
        pincode = request.POST.get('pincode')
        
        # File Upload handling
        if 'filefield' in request.FILES:
            date_str = datetime.datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
            idproof = request.FILES['filefield']
            fs = FileSystemStorage()
            fn = fs.save(date_str, idproof)
            path = fs.url(fn)
        else:
            path = "default.jpg"

        # Auto-generate password
        password = str(random.randint(1000, 9999))
        
        # Create Login
        lobj = Login(username=email, password=password, type="police")
        lobj.save()
        
        # Create Profile
        obj = POLICE(
            siname=siname, mobileno=mobileno, email=email, stationname=stationname,
            idproof=path, state=state, district=district, taluk=taluk,
            village=village, post=post, pincode=pincode, LOGIN=lobj
        )
        obj.save()
        return HttpResponse(f"<script>alert('Police Added! Password is {password}');window.location='/view_police/'</script>")
    return render(request, "admin/POLICE registration.html")

def view_police(request):
    res = POLICE.objects.all()
    return render(request, "admin/VIEW POLICE.html", {'data': res})

def police_search(request):
    siname = request.POST.get('textfield')
    res = POLICE.objects.filter(siname__icontains=siname)
    return render(request, "admin/VIEW POLICE.html", {'data': res})

def edit_police(request, id):
    res = POLICE.objects.get(id=id)
    return render(request, "admin/EDIT POLICE.html", {'data': res})

def delete_police(request, id):
    POLICE.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('Delete Successful');window.location='/view_police/'</script>")

# --- RTO MANAGEMENT (Admin Side) ---

def add_rto(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        mobileno = request.POST.get('mobileno')
        office = request.POST.get('office')
        state = request.POST.get('state')
        district = request.POST.get('district')
        pincode = request.POST.get('pincode')
        
        if 'filefield' in request.FILES:
            date_str = datetime.datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
            idproof = request.FILES['filefield']
            fs = FileSystemStorage()
            fn = fs.save(date_str, idproof)
            path = fs.url(fn)
        else:
            path = ""

        password = str(random.randint(1000, 9999))
        lobj = Login(username=email, password=password, type="rto")
        lobj.save()
        
        obj = RTO(
            name=name, email=email, mobileno=mobileno, office=office,
            state=state, district=district, pincode=pincode, idproof=path, LOGIN=lobj
        )
        obj.save()
        return HttpResponse(f"<script>alert('RTO Added! Password is {password}');window.location='/view_rto/'</script>")
    return render(request, "admin/RTO registration.html")

def view_rto(request):
    res = RTO.objects.all()
    return render(request, "admin/VIEW RTO.html", {'data': res})

def rto_search(request):
    name = request.POST.get('textfield')
    res = RTO.objects.filter(name__icontains=name)
    return render(request, "admin/VIEW RTO.html", {'data': res})

def edit_rto(request, id):
    res = RTO.objects.get(id=id)
    return render(request, "admin/EDIT RTO.html", {'data': res})

def delete_rto(request, id):
    RTO.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('Delete RTO Successful');window.location='/view_rto/'</script>")

# --- SCRAP DEALER MANAGEMENT (Admin Side) ---

def view_scrap_dealer(request):
    res = SCRAPDEALER.objects.filter(status='pending')
    return render(request, "admin/VIEW SCRAP DEALER REJECT AND APPROVEL.html", {'data': res})

def approve(request, did):
    SCRAPDEALER.objects.filter(id=did).update(status="approve")
    return HttpResponse("<script>alert('Approved');window.location='/view_aproved_scrapdealer/'</script>")

def reject(request, did):
    SCRAPDEALER.objects.filter(id=did).update(status="reject")
    return HttpResponse("<script>alert('Rejected');window.location='/view_rejected_scrapdealer/'</script>")

def view_aproved_scrapdealer(request):
    res = SCRAPDEALER.objects.filter(status="approve")
    return render(request, "admin/VIEW APPROVED SCRAP DEALER.html", {'data': res})

def view_rejected_scrapdealer(request):
    res = SCRAPDEALER.objects.filter(status="reject")
    return render(request, "admin/VIEW REJECT SCRAP DEALER.html", {'data': res})

# --- POLICE MODULE ---

def police_home(request):
    return render(request, "police/police_index.html")

def police_change_password(request):
    return render(request, "police/CHANGE PASSWORD.html")

def police_change_password_post(request):
    # Same password logic as Admin
    pass

def police_view_profile(request):
    res = POLICE.objects.get(LOGIN=request.session['lid'])
    return render(request, "police/police_profile.html", {"data": res})

def suspicious_activity(request):
    res = VEHICLE.objects.all()
    return render(request, "police/as.html", {'data': res})

def suspicious_activity_post(request):
    activity = request.POST.get('textfield')
    place = request.POST.get('textfield2')
    vehicle_id = request.POST.get('select')
    
    obj = SUSPICIOUSACTIVITY()
    obj.activity = activity
    obj.place = place
    obj.date = datetime.datetime.now().strftime('%Y-%m-%d')
    obj.VEHICLE_id = vehicle_id
    obj.POLICE = POLICE.objects.get(LOGIN_id=request.session['lid'])
    obj.save()
    
    # Blockchain interaction - Placeholder for future use
    # contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    # contract.functions.addsuspicious(...).transact({'from': web3.eth.accounts[0]})
    
    return HttpResponse("<script>alert('Suspicious activity added');window.location='/suspicious_activity/'</script>")

def view_suspicious_activity(request):
    res = SUSPICIOUSACTIVITY.objects.filter(POLICE__LOGIN_id=request.session['lid'])
    return render(request, "police/view_as.html", {'data': res})

def view_scrapped_vehicle_police(request):
    res = VEHICLE.objects.filter(rcstatus='DEACTIVE')
    return render(request, "police/VIEW SCRAPPED VEHICLE.html", {'data': res})

# --- RTO MODULE ---

def rto_home(request):
    return render(request, "rto/rto_index.html")

def rto_change_password(request):
    return render(request, "rto/CHANGE PASSWORD.html")

def rto_change_password_post(request):
    pass

def rto_view_profile(request):
    res = RTO.objects.get(LOGIN=request.session['lid'])
    return render(request, "rto/rto_profile.html", {"data": res})

def add_vehicle(request):
    if request.method == 'POST':
        regno = request.POST.get('textfield')
        chassis = request.POST.get('textfield2')
        engine = request.POST.get('textfield3')
        
        obj = VEHICLE(vehicleregistrationno=regno, chassisno=chassis, engineno=engine, rcstatus="ACTIVE")
        obj.save()
        return HttpResponse("<script>alert('Vehicle Added');window.location='/view_add_vehicle/'</script>")
    return render(request, "rto/add_vehicle.html")

def view_add_vehicle(request):
    res = VEHICLE.objects.all()
    return render(request, "rto/VIEW VEHICLE.html", {'data': res})

def edit_vehicle(request, id):
    res = VEHICLE.objects.get(id=id)
    return render(request, "rto/edit_vehicle.html", {'data': res})

def edit_vehicle_post(request):
    id = request.POST.get('id')
    obj = VEHICLE.objects.get(id=id)
    obj.vehicleregistrationno = request.POST.get('textfield')
    obj.save()
    return HttpResponse("<script>alert('Edit Successful');window.location='/view_add_vehicle/'</script>")

def delete_vehicle(request, id):
    VEHICLE.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('Delete Successful');window.location='/view_add_vehicle/'</script>")

def vehicle_search(request):
    regno = request.POST.get('textfield')
    res = VEHICLE.objects.filter(vehicleregistrationno__icontains=regno)
    return render(request, "rto/VIEW VEHICLE.html", {'data': res})

def view_scrapdealers_profile(request):
    res = SCRAPDEALER.objects.filter(status="approve")
    return render(request, "rto/view scrapdealers.html", {"data": res})

def view_user_request_rto(request):
    return render(request, "rto/view request rto.html")

def view_scrapped_vehicle_rto(request):
    res = VEHICLE.objects.filter(rcstatus="DEACTIVATE")
    return render(request, "rto/view scrapped vehicle.html", {'data': res})

def certificate_rto(request, vid, reqida):
    obj = CERTIFICATE()
    obj.certificate = "/media/dummy_cert.jpg"
    obj.certifieddate = datetime.datetime.now().strftime("%Y-%m-%d")
    obj.VEHICLE_id_id = vid
    obj.RTO_id = RTO.objects.get(LOGIN_id=request.session['lid'])
    obj.save()
    
    VEHICLE.objects.filter(id=vid).update(rcstatus="DEACTIVATE")
    return HttpResponse("<script>alert('Certificate Issued');window.location='/view_certificate_rto/'</script>")

def view_certificate_rto(request):
    res = CERTIFICATE.objects.all()
    return render(request, "rto/view certificates.html", {'data': res})

# --- SCRAP DEALER MODULE ---

def scrapdealer_home(request):
    return render(request, "scrapdealer/scrapdealer_index.html")

def form_scrap_dealer(request):
    if request.method == 'POST':
        firstname = request.POST.get('firstname')
        secondname = request.POST.get('secondname')
        email = request.POST.get('email')
        mobileno = request.POST.get('mobileno')
        password = request.POST.get('password')
        state = request.POST.get('state')
        district = request.POST.get('district')
        pincode = request.POST.get('pincode')
        
        if 'filefield' in request.FILES:
            date_str = datetime.datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
            idproof = request.FILES['filefield']
            fs = FileSystemStorage()
            fn = fs.save(date_str, idproof)
            path = fs.url(fn)
        else:
            path = ""
        
        lobj = Login(username=email, password=password, type="scrapdealer")
        lobj.save()
        
        obj = SCRAPDEALER(
            firstname=firstname, secondname=secondname, email=email,
            mobileno=mobileno, state=state, district=district, pincode=pincode,
            idproof=path, status='pending', LOGIN=lobj
        )
        obj.save()
        return HttpResponse("<script>alert('Registration Successful! Wait for Admin Approval');window.location='/login/'</script>")
    return render(request, "scrapdealer/scrapdealer signup index.html")

def view_profile(request):
    res = SCRAPDEALER.objects.get(LOGIN=request.session['lid'])
    return render(request, "scrapdealer/scrapdealer profile.html", {"data": res})

def edit_profile(request):
    pass

def view_user_request(request):
    return render(request, "scrapdealer/view request.html")

def view_approved_user_request(request):
    return render(request, "scrapdealer/approved_request.html")

def view_rejected_user_request(request):
    return render(request, "scrapdealer/rejected_request.html")

# --- MACHINE LEARNING & API (Damage Detection) ---

def prediction(request):
    predicted_price = None  # Start with nothing
    
    if request.method == 'POST':
        try:
            # 1. Get the numbers you typed in the form
            year = int(request.POST.get('year', 2015))
            km = int(request.POST.get('km_driven', 50000))
            fuel = int(request.POST.get('fuel', 1))
            trans = int(request.POST.get('transmission', 1))
            
            # 2. Logic: Start with a base price
            base_price = 600000
            
            # 3. Apply Depreciation (Older cars are cheaper)
            # Example: Lose ₹25,000 for every year old the car is
            current_year = 2025
            age = current_year - year
            depreciation = age * 25000
            
            # 4. Apply Mileage reduction (More KM = cheaper)
            km_loss = km * 0.5
            
            # 5. Calculate final result
            final_price = base_price - depreciation - km_loss
            
            # Boost price for Diesel (1) or Automatic (2)
            if fuel == 1: 
                final_price += 50000
            if trans == 2:
                final_price += 40000
            
            # Don't let the price go below zero!
            if final_price < 20000:
                final_price = 20000
                
            predicted_price = round(final_price, 2)

        except Exception as e:
            return HttpResponse(f"Error: {e}")

    # Send the result back to the HTML page
    return render(request, 'prediction_user.html', {'predicted_price': predicted_price})

def damageprediction(request):
    try:
        if request.method == 'POST':
            # Simulated response for Mac M4 compatibility
            return JsonResponse({'status': 'ok', 'damagelevel': "Damage percentage is 45% (Simulation)"})
    except Exception as e:
        return JsonResponse({'status': 'error', 'msg': str(e)})
    return JsonResponse({'status': 'error', 'msg': 'Invalid Request'})

# --- ANDROID API (JSON Responses) ---

def and_user_login(request):
    usernam = request.POST.get('username')
    passwor = request.POST.get('password')
    res = Login.objects.filter(username=usernam, password=passwor, type='user')
    if res.exists():
        return JsonResponse({'status': 'ok', 'lid': str(res[0].id)})
    return JsonResponse({'status': 'not ok'})

def user_view_profile(request):
    lid = request.POST.get('lid')
    try:
        res = USER.objects.get(LOGIN_id=lid)
        return JsonResponse({
            'status': 'ok',
            'firstname': res.firstname,
            'email': res.email,
            'phonenumber': res.phonenumber
        })
    except:
        return JsonResponse({'status': 'error', 'msg': 'User not found'})