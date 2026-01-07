from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager


class TimeStampedModel(models.Model):
    createddate = models.DateTimeField(auto_now_add=True, db_column='createddate')
    updateddate = models.DateTimeField(auto_now=True, db_column='updateddate')

    class Meta:
        abstract = True


class UserRoleMaster(TimeStampedModel):
    id = models.BigAutoField(primary_key=True)
    role = models.CharField(max_length=20, unique=True, db_column='role')

    class Meta:
        managed = True
        db_table = "userrole_master"

    def __str__(self):
        return self.role


class UserManager(BaseUserManager):
    def create_user(self, username, mobile_number, password=None):
        if not username:
            raise ValueError("Username is required")
        if not mobile_number:
            raise ValueError("Mobile number is required")

        user = self.model(
            username=username,
            mobile_number=mobile_number,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, mobile_number, password):
        user = self.create_user(username, mobile_number, password)
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


class AuthUser(AbstractBaseUser, PermissionsMixin, TimeStampedModel):
    id = models.BigAutoField(primary_key=True)

    username = models.CharField(
        max_length=150, unique=True, db_column='username'
    )

    mobile_number = models.CharField(
        max_length=15, unique=True, db_column='mobile_number'
    )

    role = models.ForeignKey(
        UserRoleMaster,
        on_delete=models.CASCADE,
        related_name='users',
        db_column='role',
        null=True
    )

    is_active = models.BooleanField(default=True, db_column='is_active')
    is_staff = models.BooleanField(default=False, db_column='is_staff')

    objects = UserManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['mobile_number']

    class Meta:
        managed = True
        db_table = "auth_user"

    def __str__(self):
        return self.username
