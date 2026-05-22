from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Member
from django.db.models import Q

def members(request):
    mymembers = Member.objects.all().values()
    template = loader.get_template('all_members.html')
    context = {
        'mymembers': mymembers,
    }
    return HttpResponse(template.render(context, request))

def details(request, slug):
  mymember = Member.objects.get(slug=slug)
  template = loader.get_template('details.html')
  context = {
    'mymember': mymember,
  }
  return HttpResponse(template.render(context, request))

def main(request):
  template = loader.get_template('main.html')
  return HttpResponse(template.render())

def testing(request):
  # mydata = Member.objects.values_list('firstname', flat=True) flat=True to get singlr value and no extra value for eg: with out falt=True value are [('Emily'),....] and so on with flat=True it is [Emily,.. and so on]
  # mydata = Member.objects.filter(firstname='Emil').values()
  # mydata = Member.objects.filter(lastname='Refsnes', id=2).values()
  # mydata = Member.objects.filter(firstname='Emil').values() | Member.objects.filter(firstname='Tobias').values() this is a Union query it will rrun 2 separate Query and combine the outbut to give answer
  # mydata = Member.objects.filter(Q(firstname='Emil') | Q(firstname='Tobias')).values() # 'Q' is using for qptimizing the Query as if i only use this '|' then there are 2 query runig this is a union and not a OR query
  # mydata = Member.objects.filter(firstname__startswith='L').values()
  mydata = Member.objects.all().order_by('-joined_date', '-id').values() #The first args(argument) will be consider first if the value is same for 2 records then and only then the 2nd args will be used. 
  template = loader.get_template('template.html')
  context = {
  'mymembers': mydata,
  }
  return HttpResponse(template.render(context, request))
  
  # mydata = Member.objects.all().values()
  # template = loader.get_template('template.html')
  # context = {
  #   'mymembers': mydata,
  # }
  # return HttpResponse(template.render(context, request))


# def testing(request):
  # mymembers = Member.objects.all().values()
  # template = loader.get_template('template.html')
  # context = {
  #   # 'members': mymembers,
  #   # 'emptytestobject': [],
  #   'fruits': ['Apple', 'Banana', 'Cherry', 'Oranges', 'Kiwi'], 
  # }
  # return HttpResponse(template.render(context, request))
  # template = loader.get_template('template.html')
  # return HttpResponse(template.render())
