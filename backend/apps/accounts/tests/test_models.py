import pytest

from apps.accounts.models import User


@pytest.mark.django_db
def test_create_user_normalizes_email_and_hashes_password():
    user = User.objects.create_user(email="Maria@EXAMPLE.COM", password="S3cure-pass!")

    assert user.email == "Maria@example.com"
    assert user.password != "S3cure-pass!"
    assert user.check_password("S3cure-pass!")
    assert user.is_staff is False


@pytest.mark.django_db
def test_create_superuser_sets_staff_flag():
    superuser = User.objects.create_superuser(
        email="admin@example.com", password="S3cure-pass!"
    )

    assert superuser.is_staff is True
    assert superuser.is_superuser is True


def test_create_user_without_email_raises_error():
    with pytest.raises(ValueError):
        User.objects.create_user(email=None, password="S3cure-pass!")
