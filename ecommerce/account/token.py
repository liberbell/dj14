from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.utils import six

class UserVerificationTokenGenerator(PasswordResetTokenGenerator):
    
    def _make_hash_value(self, user, timestamp):
        user_id = six.text_type(user.pk)
        return super()._make_hash_value(user, timestamp)