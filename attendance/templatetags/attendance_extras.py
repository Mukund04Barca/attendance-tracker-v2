from django import template
from django.conf import settings

register = template.Library()


@register.filter
def get_item(dictionary, key):
    """Get dict item by key (supports int/str keys)."""
    if isinstance(dictionary, dict):
        # try int key first, then str key
        if key in dictionary:
            return dictionary.get(key)
        try:
            return dictionary.get(int(key))
        except (ValueError, TypeError):
            return dictionary.get(str(key))
    return None


@register.filter(name='list')
def to_list(value):
    """Convert a set/queryset to a list for JSON serialization in templates."""
    try:
        return sorted(list(value))
    except Exception:
        return list(value)
@register.filter
def abs_val(value):
    """Return the absolute value of a number."""
    try:
        return abs(float(value))
    except (ValueError, TypeError):
        return value

@register.filter
def percentage(value, arg):
    """Calculate percentage: (value / arg) * 100."""
    try:
        return min(float(value) / float(arg) * 100, 100)
    except (ValueError, TypeError, ZeroDivisionError):
        return 0


@register.filter
def day_target(date):
    """Target working hours for a calendar date: Saturday uses saturday_hours_target (default 6), other days daily_hours_target (default 9)."""
    cfg = getattr(settings, "ATTENDANCE_CONFIG", {})
    try:
        if date.weekday() == 5:
            return float(cfg.get("saturday_hours_target", 6))
        return float(cfg.get("daily_hours_target", 9))
    except (AttributeError, TypeError, ValueError):
        return 9.0


@register.filter
def bar_state(hours, target):
    """'ok' when hours meet the target, 'warn' when within 2h of it, otherwise 'low'."""
    try:
        h, t = float(hours), float(target)
    except (TypeError, ValueError):
        return "low"
    if h >= t:
        return "ok"
    if h >= t - 2:
        return "warn"
    return "low"
