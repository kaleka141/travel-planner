"""Стилизованные формы стандартных представлений аутентификации (ПР14).

Каждая форма унаследована от соответствующей формы Django
и добавляет полям CSS-класс Bootstrap — без изменения
логики проверок.
"""
from django.contrib.auth.forms import (
    AuthenticationForm,
    PasswordChangeForm,
    PasswordResetForm,
    SetPasswordForm,
)


def _add_form_control(form):
    for field in form.fields.values():
        css = field.widget.attrs.get("class", "")
        field.widget.attrs["class"] = f"{css} form-control".strip()
    return form


class StyledAuthenticationForm(AuthenticationForm):
    """Форма входа с Bootstrap-стилями полей."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _add_form_control(self)


class StyledPasswordChangeForm(PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _add_form_control(self)


class StyledPasswordResetForm(PasswordResetForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _add_form_control(self)


class StyledSetPasswordForm(SetPasswordForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _add_form_control(self)
