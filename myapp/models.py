from django.db import models

class Login(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    type = models.CharField(max_length=100)

class USER(models.Model):
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)
    firstname = models.CharField(max_length=100)
    secondname = models.CharField(max_length=100)
    dateofbirth = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    idproof = models.CharField(max_length=300)
    housename = models.CharField(max_length=100)
    buildingno = models.CharField(max_length=100)
    pincode = models.CharField(max_length=100)
    village = models.CharField(max_length=100)
    taluk = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    adaarno = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phonenumber = models.CharField(max_length=100)
    photo = models.CharField(max_length=300)

class POLICE(models.Model):
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)
    siname = models.CharField(max_length=100)
    mobileno = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    stationname = models.CharField(max_length=100)
    idproof = models.CharField(max_length=300)
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    taluk = models.CharField(max_length=100)
    village = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    pincode = models.CharField(max_length=100)

class RTO(models.Model):
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    dateofbirth = models.DateField(null=True)
    gender = models.CharField(max_length=100)
    mobileno = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    taluk = models.CharField(max_length=100)
    village = models.CharField(max_length=100)
    office = models.CharField(max_length=100)
    buildingno = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    pincode = models.CharField(max_length=100)
    idproof = models.CharField(max_length=300)

class SCRAPDEALER(models.Model):
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)
    firstname = models.CharField(max_length=100)
    secondname = models.CharField(max_length=100)
    idproof = models.CharField(max_length=300)
    mobileno = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    taluk = models.CharField(max_length=100)
    village = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    pincode = models.CharField(max_length=100)
    status = models.CharField(max_length=100) # pending, approve, reject

class VEHICLE(models.Model):
    vehicleregistrationno = models.CharField(max_length=100)
    chassisno = models.CharField(max_length=100)
    engineno = models.CharField(max_length=100)
    registrationdate = models.CharField(max_length=100)
    fitnessvaliduptodate = models.CharField(max_length=100)
    adhaarno = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    vehicleclass = models.CharField(max_length=100)
    fueltype = models.CharField(max_length=100)
    rcstatus = models.CharField(max_length=100) # ACTIVE / DEACTIVATE
    color = models.CharField(max_length=100)

class SUSPICIOUSACTIVITY(models.Model):
    POLICE = models.ForeignKey(POLICE, on_delete=models.CASCADE)
    VEHICLE = models.ForeignKey(VEHICLE, on_delete=models.CASCADE, null=True)
    date = models.CharField(max_length=100)
    activity = models.CharField(max_length=100)
    place = models.CharField(max_length=100)

class REQUEST(models.Model):
    status = models.CharField(max_length=100)
    reqid = models.IntegerField() # Linked to Blockchain ID

class CERTIFICATE(models.Model):
    RTO_id = models.ForeignKey(RTO, on_delete=models.CASCADE)
    VEHICLE_id = models.ForeignKey(VEHICLE, on_delete=models.CASCADE)
    certifieddate = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    certificate = models.CharField(max_length=300) # Path to file

class COMPLAINT(models.Model):
    USER = models.ForeignKey(USER, on_delete=models.CASCADE)
    complaint = models.CharField(max_length=400)
    date = models.DateField()
    reply = models.CharField(max_length=200)
    status = models.CharField(max_length=200)