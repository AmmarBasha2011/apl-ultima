Last updated: 2026-12-08

# مكتبة ultima للغة APL

مكتبة ultima للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ultima`.

## التثبيت

```
عمار مكتبة تحميل ultima
```

أو من داخل مشروعك:

```apl
استورد ultima
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ultima`، فلازم تكون متسطبة:

```
pip install ultima
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 39، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ولتيما_ارجس_ارجس` | `ultima.args.Args` | دالة |
| `ولتيما_ارجس_ارجس_كانونيز` | `ultima.args.Args.canonize` | دالة |
| `ولتيما_باكيند_باكيند` | `ultima.backend.Backend` | دالة |
| `ولتيما_باكيند_باكيند_بارس_ن_وركيرس` | `ultima.backend.Backend.parse_n_workers` | دالة |
| `ولتيما_باكيند_باكيند_ديسيرياليز` | `ultima.backend.Backend.deserialize` | دالة |
| `ولتيما_باكيند_باكيند_سيرياليز` | `ultima.backend.Backend.serialize` | دالة |
| `ولتيما_باكيند_باكيند_شوتدون` | `ultima.backend.Backend.shutdown` | دالة |
| `ولتيما_باكيند_ثريدينج_باكيند` | `ultima.backend.ThreadingBackend` | دالة |
| `ولتيما_باكيند_ثريدينج_باكيند_بارس_ن_وركيرس` | `ultima.backend.ThreadingBackend.parse_n_workers` | دالة |
| `ولتيما_باكيند_جلب_باكيند` | `ultima.backend.get_backend` | دالة |
| `ولتيما_باكيند_مولتيبروسيسينج_باكيند` | `ultima.backend.MultiprocessingBackend` | دالة |
| `ولتيما_باكيند_مولتيبروسيسينج_باكيند_بارس_ن_وركيرس` | `ultima.backend.MultiprocessingBackend.parse_n_workers` | دالة |
| `ولتيما_باكيند_مولتيبروسيسينج_باكيند_ديسيرياليز` | `ultima.backend.MultiprocessingBackend.deserialize` | دالة |
| `ولتيما_باكيند_مولتيبروسيسينج_باكيند_سيرياليز` | `ultima.backend.MultiprocessingBackend.serialize` | دالة |
| `ولتيما_باكيند_مولتيبروسيسينج_باكيند_شوتدون` | `ultima.backend.MultiprocessingBackend.shutdown` | دالة |
| `ولتيما_باكيند_مولتيبروسيسينج_سباون_باكيند` | `ultima.backend.MultiprocessingSpawnBackend` | دالة |
| `ولتيما_باكيند_مولتيبروسيسينج_فورك_باكيند` | `ultima.backend.MultiprocessingForkBackend` | دالة |
| `ولتيما_باكيند_مولتيبروسيسينج_فوركسيرفير_باكيند` | `ultima.backend.MultiprocessingForkserverBackend` | دالة |
| `ولتيما_باكيند_ينلين_باكيند` | `ultima.backend.InlineBackend` | دالة |
| `ولتيما_باكيند_ينلين_باكيند_بارس_ن_وركيرس` | `ultima.backend.InlineBackend.parse_n_workers` | دالة |
| `ولتيما_بفر_بوفيريد_فوتور_ريسولفير` | `ultima.bfr.BufferedFutureResolver` | دالة |
| `ولتيما_بفر_بوفيريد_فوتور_ريسولفير_تيرمينات` | `ultima.bfr.BufferedFutureResolver.terminate` | دالة |
| `ولتيما_بفر_بوفيريد_فوتور_ريسولفير_لوجير` | `ultima.bfr.BufferedFutureResolver.logger` | دالة |
| `ولتيما_بفر_كيد_فوتور` | `ultima.bfr.KeyedFuture` | دالة |
| `ولتيما_وتيلس_باتشيس` | `ultima.utils.batches` | دالة |
| `ولتيما_وتيلس_تزامن_كاونتير` | `ultima.utils.SyncCounter` | دالة |
| `ولتيما_وتيلس_تزامن_كاونتير_جلب_التالي_قيمة` | `ultima.utils.SyncCounter.get_next_value` | دالة |
| `ولتيما_وتيلس_كلاس_لوجير` | `ultima.utils.class_logger` | دالة |
| `ولتيما_وركفورك_وركفورك` | `ultima.workforce.Workforce` | دالة |
| `ولتيما_وركفورك_وركفورك_دو_واحد` | `ultima.workforce.Workforce.do_one` | دالة |
| `ولتيما_وركفورك_وركفورك_سوبميت` | `ultima.workforce.Workforce.submit` | دالة |
| `ولتيما_وركفورك_وركفورك_شوتدون` | `ultima.workforce.Workforce.shutdown` | دالة |
| `ولتيما_وركفورك_وركفورك_طبّق` | `ultima.workforce.Workforce.map` | دالة |
| `ولتيما_وركفورك_وركفورك_لوجير` | `ultima.workforce.Workforce.logger` | دالة |
| `ولتيما_وركفورك_ولتيماب` | `ultima.workforce.ultimap` | دالة |
| `ولتيما_ينلين_ينلين_فوتور` | `ultima.inline.InlineFuture` | دالة |
| `ولتيما_ينلين_ينلين_فوتور_نتيجة` | `ultima.inline.InlineFuture.result` | دالة |
| `ولتيما_ينلين_ينلين_يكسيكوتور` | `ultima.inline.InlineExecutor` | دالة |
| `ولتيما_ينلين_ينلين_يكسيكوتور_سوبميت` | `ultima.inline.InlineExecutor.submit` | دالة |
| `ولتيما_باكيند_ثريدينج_باكيند_NAME` | `ultima.backend.ThreadingBackend.NAME` | ثابت |
| `ولتيما_باكيند_مولتيبروسيسينج_باكيند_NAME` | `ultima.backend.MultiprocessingBackend.NAME` | ثابت |
| `ولتيما_باكيند_مولتيبروسيسينج_سباون_باكيند_NAME` | `ultima.backend.MultiprocessingSpawnBackend.NAME` | ثابت |
| `ولتيما_باكيند_مولتيبروسيسينج_سباون_باكيند_كونتيكست` | `ultima.backend.MultiprocessingSpawnBackend.CONTEXT` | ثابت |
| `ولتيما_باكيند_مولتيبروسيسينج_فورك_باكيند_NAME` | `ultima.backend.MultiprocessingForkBackend.NAME` | ثابت |
| `ولتيما_باكيند_مولتيبروسيسينج_فورك_باكيند_كونتيكست` | `ultima.backend.MultiprocessingForkBackend.CONTEXT` | ثابت |
| `ولتيما_باكيند_مولتيبروسيسينج_فوركسيرفير_باكيند_NAME` | `ultima.backend.MultiprocessingForkserverBackend.NAME` | ثابت |
| `ولتيما_باكيند_مولتيبروسيسينج_فوركسيرفير_باكيند_كونتيكست` | `ultima.backend.MultiprocessingForkserverBackend.CONTEXT` | ثابت |
| `ولتيما_باكيند_ينلين_باكيند_NAME` | `ultima.backend.InlineBackend.NAME` | ثابت |
| `ولتيما_بفر_بوفيريد_فوتور_ريسولفير_SYNC_مهلة` | `ultima.bfr.BufferedFutureResolver.SYNC_TIMEOUT` | ثابت |
