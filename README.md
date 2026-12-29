Last updated: 2026-12-06

# مكتبة oschmod للغة APL

مكتبة oschmod للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oschmod`.

## التثبيت

```
عمار مكتبة تحميل oschmod
```

أو من داخل مشروعك:

```apl
استورد oschmod
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oschmod`، فلازم تكون متسطبة:

```
pip install oschmod
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 30، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وستشمود_افتح_جديد` | `oschmod.open_new` | دالة |
| `وستشمود_انسخ_نمط` | `oschmod.copy_mode` | دالة |
| `وستشمود_برينت_نمط_بيرميسيونس` | `oschmod.print_mode_permissions` | دالة |
| `وستشمود_برينت_وبج_معلومات` | `oschmod.print_obj_info` | دالة |
| `وستشمود_برينت_وين_اك_نوع` | `oschmod.print_win_ace_type` | دالة |
| `وستشمود_برينت_وين_بيرميسيونس` | `oschmod.print_win_permissions` | دالة |
| `وستشمود_برينت_وين_ينهيريتانك` | `oschmod.print_win_inheritance` | دالة |
| `وستشمود_بيرم_تيست` | `oschmod.perm_test` | دالة |
| `وستشمود_جلب_جمّع` | `oschmod.get_group` | دالة |
| `وستشمود_جلب_فول_نمط` | `oschmod.get_full_mode` | دالة |
| `وستشمود_جلب_نمط` | `oschmod.get_mode` | دالة |
| `وستشمود_جلب_وبجيكت_نوع` | `oschmod.get_object_type` | دالة |
| `وستشمود_جلب_ونير` | `oschmod.get_owner` | دالة |
| `وستشمود_جلب_يفيكتيف_نمط` | `oschmod.get_effective_mode` | دالة |
| `وستشمود_سيد_كونفليكت_خطأ` | `oschmod.SidConflictError` | دالة |
| `وستشمود_ضبط_نمط` | `oschmod.set_mode` | دالة |
| `وستشمود_ضبط_نمط_ريكورسيف` | `oschmod.set_mode_recursive` | دالة |
| `وستشمود_كلي_مين` | `oschmod.cli.main` | دالة |
| `وستشمود_كونفيرت_حالة_إلى_وين` | `oschmod.convert_stat_to_win` | دالة |
| `وستشمود_كونفيرت_وين_إلى_حالة` | `oschmod.convert_win_to_stat` | دالة |
| `وستشمود_مكدير` | `oschmod.mkdir` | دالة |
| `وستشمود_نمط_إلى_سيمبوليك` | `oschmod.mode_to_symbolic` | دالة |
| `وستشمود_نمط_خطأ` | `oschmod.ModeError` | دالة |
| `وستشمود_وين_جلب_بيرميسيونس` | `oschmod.win_get_permissions` | دالة |
| `وستشمود_وين_جلب_جمّع_سيد` | `oschmod.win_get_group_sid` | دالة |
| `وستشمود_وين_جلب_وبجيكت_سيدس` | `oschmod.win_get_object_sids` | دالة |
| `وستشمود_وين_جلب_وثير_سيد` | `oschmod.win_get_other_sid` | دالة |
| `وستشمود_وين_جلب_وسير_نوع` | `oschmod.win_get_user_type` | دالة |
| `وستشمود_وين_جلب_ونير_سيد` | `oschmod.win_get_owner_sid` | دالة |
| `وستشمود_وين_ضبط_بيرميسيونس` | `oschmod.win_set_permissions` | دالة |
| `وستشمود_FILE` | `oschmod.FILE` | ثابت |
| `وستشمود_GROUP` | `oschmod.GROUP` | ثابت |
| `وستشمود_HAS_PWD` | `oschmod.HAS_PWD` | ثابت |
| `وستشمود_HAS_بيوين32` | `oschmod.HAS_PYWIN32` | ثابت |
| `وستشمود_IS_نوافذ` | `oschmod.IS_WINDOWS` | ثابت |
| `وستشمود_OTHER` | `oschmod.OTHER` | ثابت |
| `وستشمود_OWNER` | `oschmod.OWNER` | ثابت |
| `وستشمود_READ` | `oschmod.READ` | ثابت |
| `وستشمود_USERS_SID` | `oschmod.USERS_SID` | ثابت |
| `وستشمود_WRITE` | `oschmod.WRITE` | ثابت |
| `وستشمود_اوثينتيكاتيد_USERS_SID` | `oschmod.AUTHENTICATED_USERS_SID` | ثابت |
| `وستشمود_ديريكتوري` | `oschmod.DIRECTORY` | ثابت |
| `وستشمود_سيستيم_SID` | `oschmod.SYSTEM_SID` | ثابت |
| `وستشمود_يفيريون_SID` | `oschmod.EVERYONE_SID` | ثابت |
| `وستشمود_يكسيكوت` | `oschmod.EXECUTE` | ثابت |
