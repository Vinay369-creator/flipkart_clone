from django.template import Library

register=Library()


def multiple(val):
    return int(val)
register.filter('multiple',multiple)


def compress(val):
    dis=int(val)
    return val-dis
register.filter('compress',compress)


@register.filter('discount')
def discount(val):
    if val < 101:
        return  val
    elif val >=100 and val <=500:
        return int(val%10)
    elif val >501:
        return int(val%25)
    

@register.filter('afterdisount')
def afterdisount(val):
    disval=discount(val)
    return val-disval


@register.filter('increasediscount')
def increasediscount(val):
     v=val * 0.13
     return val +v

@register.filter('adiscount')
def adiscount(val):
     v=round(val * 0.13,2)
     return -v
@register.filter('final')
def adiscount(val):
     return val+discount(val)

@register.filter('shpping_charges')
def discount(val):
    if val < 100:
        return 19
    elif val >=100 and val <=500:
        return 49
    elif val >501:
        return 99
    
    
@register.filter('savings')
def adiscount(val):
     return round(-val+increasediscount(val),2)