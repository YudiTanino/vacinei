from django import template

register = template.Library()

@register.filter
def final(value):
    return str(value)[-10:]