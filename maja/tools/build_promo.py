#!/usr/bin/env python3
# [claude] Builds the two static landing pages (FR + EN) so search engines and AI
# crawlers read the full text without running JavaScript.
#   python3 maja/tools/build_promo.py   ->  maja/public/promo.html, maja/public/promo-en.html
# Edit the texts in T below, run, commit both outputs.
import json, pathlib, html

BASE = 'https://e30goodman.github.io/maja/'
PHONE = '41782205262'
# Booking API on Artem's server (/mnt/data/bass-booking): free slots come from his Google Calendar, he confirms in Telegram
BOOK_URL = 'https://book.shareyourstuff.lol'
OG_IMG = BASE + 'images/og-cours-basse-lausanne.png'
OUT = pathlib.Path(__file__).resolve().parent.parent / 'public'
CITIES = ['Lausanne', 'Pully', 'Lutry', 'Paudex', 'Belmont-sur-Lausanne', 'Epalinges', 'Le Mont-sur-Lausanne', 'Prilly', 'Renens',
          'Crissier', 'Ecublens', 'Chavannes-près-Renens', 'Bussigny', 'Saint-Sulpice', 'Cheseaux-sur-Lausanne', 'Romanel-sur-Lausanne',
          'Savigny', 'Cully', 'Chexbres', 'Morges', 'Vevey', 'La Tour-de-Peilz', 'Montreux', 'Rolle', 'Gland', 'Nyon',
          'Cossonay', 'Echallens', 'Oron', 'Yverdon-les-Bains', 'Aigle']

T = {
 'fr': dict(
  file='promo.html', locale='fr_CH',
  title='Cours de basse à Lausanne et Pully (Vaud) | Artem Molodtsov',
  desc="Professeur de guitare basse basé à Pully, près de Lausanne (Vaud). Cours pour débutants et avancés : jazz, funk, metal, rock, improvisation. Plus de 20 ans de scène. 60 CHF l'heure, à Pully, à domicile ou en ligne.",
  eyebrow='BassMastery · Artem Molodtsov',
  h1='Cours de basse à Lausanne et Pully',
  sub='Prof de basse (guitare basse, basse électrique) dans le canton de Vaud — débutants, adultes, avancés',
  video_title='Artem — professeur de basse à Lausanne, démonstration',
  categories='Styles et vidéos',
  cats=[('jazz-funk','Jazz / Funk'),('fusion','Fusion'),('metal','Metal'),('rock','Rock'),('exercices','Exercices'),('jam','Jam / Improvisation'),('bass-seul','Basse solo')],
  book='Réserver un cours', book_hint='60 min · 60 CHF · à Pully, à domicile ou en ligne', book_name='Prénom', book_mail='E-mail', book_note='Message (facultatif)', book_send='Demander ce créneau', book_done='Demande envoyée ! Artem te confirme le cours par e-mail.', book_taken='Ce créneau vient d’être pris. Choisis-en un autre.', book_err='Le calendrier ne répond pas. Écris-moi sur WhatsApp, juste en dessous.', book_load='Chargement des horaires…',
  whatsapp='Écrire sur WhatsApp',
  wa_text="Bonjour Artem, vos cours m'intéressent. Pourrions-nous en discuter ?",
  email_toggle='Écrire par e-mail', email_from='Votre e-mail', email_subject='Sujet', email_body='Message',
  email_send="Envoyer l'e-mail", email_sending='Envoi en cours…',
  email_success='E-mail envoyé. Merci, Artem vous répondra bientôt.',
  email_error="Erreur d'envoi. Réessayez ou utilisez WhatsApp.",
  preset_subject='Cours de basse — BassMastery', reply_label='E-mail de réponse',
  zone_title='Cours de basse autour de Lausanne', zone_intro='Élèves bienvenus de Lausanne et de toute la région\u00a0:',
  info_title='En bref',
  info=[('map-pin','Où','Chez moi à Pully, aux portes de Lausanne, ou cours de basse à domicile\u00a0: je me déplace chez toi. Cours de basse en ligne aussi. Élèves bienvenus de tout le canton de Vaud.'),
        ('wallet','Tarif','60 CHF le cours d\'une heure.'),
        ('bar-chart-3','Niveaux','Du tout premier cours jusqu\'au niveau avancé.'),
        ('music','Styles','Jazz, funk, fusion, metal, rock, improvisation, basse solo.'),
        ('languages','Langues','Cours en français, en anglais ou en russe.')],
  bio_title='Salut, je suis Artem !',
  bio=["Que tu n'aies jamais touché une basse ou que tu cherches à perfectionner ton groove, je suis là pour t'accompagner. Avec plus de 20 ans d'expérience, j'ai eu la chance de jouer sur de grandes scènes et d'enregistrer des albums. Aujourd'hui, je souhaite partager cette passion avec toi.",
       "Mon approche est simple : on avance à ton rythme. Si tu débutes, nous verrons ensemble les bases pour te familiariser avec l'instrument. Si tu as déjà de l'expérience, nous explorerons des techniques plus avancées pour rendre ton jeu fluide et expressif. Le tout, en jouant la musique que tu aimes : mes leçons sont toujours adaptées à tes goûts, que tu veuilles reprendre tes morceaux préférés ou composer tes propres lignes.",
       "Au-delà de la technique, nous travaillerons l'oreille musicale et l'état d'esprit. Apprendre la musique peut parfois être intimidant, c'est pourquoi je m'efforce de créer un environnement détendu, sans pression, pour que tu puisses surmonter les blocages et simplement profiter du voyage.",
       "Je suis persuadé que chacun a un potentiel musical à exploiter. Si mon approche te parle, n'hésite pas à m'envoyer un message pour qu'on discute de tes objectifs !"],
  other_title='Guitare et finger drumming aussi',
  other_text="Ma spécialité, c'est la basse. Mais si tu veux démarrer la guitare ou le finger drumming (pad de batterie), je t'apprends les bases : les premiers accords et rythmes, jouer en mesure, tes premiers morceaux — de quoi poser des fondations solides.",
  faq_title='Questions fréquentes',
  faq=[("Où ont lieu les cours de basse ?","Chez moi à Pully, juste à côté de Lausanne, ou chez toi : je me déplace dans la région lausannoise et le canton de Vaud. Écris-moi et on voit ensemble le lieu et l'horaire qui te conviennent."),
       ("Proposes-tu des cours de basse en ligne ?","Oui. Les cours de basse en ligne se font en visio, au même tarif\u00a0: pratique si tu habites loin de Lausanne."),
       ("Quel est le prix d'un cours de basse ?","60 CHF le cours d'une heure."),
       ("Les cours de basse sont-ils aussi pour les adultes ?","Oui. On peut commencer la basse à tout âge, et on avance à ton rythme."),
       ("Cours de basse pour débutant : je n'ai jamais joué, c'est possible ?","Oui. On commence par les bases — tenue de l'instrument, rythme, premières lignes — et tu joues de vrais morceaux dès le début."),
       ("Quels styles peut-on travailler ?","Jazz, funk, fusion, metal, rock, improvisation et basse solo. On part toujours de la musique que tu aimes."),
       ("Est-ce que tu enseignes d'autres instruments ?","Ma spécialité est la basse. J'enseigne aussi les bases de la guitare et du finger drumming (pad de batterie) pour les débutants."),
       ("En quelle langue se passent les cours ?","En français, en anglais ou en russe, comme tu préfères."),
       ("Comment commencer ?","Réserve directement une date dans le calendrier de cette page, ou envoie-moi un message sur WhatsApp ou par e-mail pour discuter de tes objectifs.")],
  service_names=['Cours de basse', 'Cours de basse en ligne', 'Cours de guitare pour débutants', 'Cours de finger drumming (pad)'],
  job='Professeur de basse',
 ),
 'en': dict(
  file='promo-en.html', locale='en_GB',
  title='Bass Guitar Lessons in Lausanne & Pully (Vaud) | Artem Molodtsov',
  desc="Bass guitar teacher based in Pully, next to Lausanne, Switzerland. Lessons for beginners and advanced players: jazz, funk, metal, rock, improvisation. 20+ years on stage. CHF 60 per hour, in Pully, at your home or online.",
  eyebrow='BassMastery · Artem Molodtsov',
  h1='Bass Lessons in Lausanne & Pully',
  sub='Bass guitar teacher in the canton of Vaud — beginners, adults, advanced',
  video_title='Artem — bass teacher in Lausanne, playing demo',
  categories='Styles and videos',
  cats=[('jazz-funk','Jazz / Funk'),('fusion','Fusion'),('metal','Metal'),('rock','Rock'),('exercices','Exercises'),('jam','Jam / Improvisation'),('bass-seul','Solo Bass')],
  book='Book a lesson', book_hint='60 min · CHF 60 · in Pully, at your place or online', book_name='Name', book_mail='Email', book_note='Message (optional)', book_send='Request this time', book_done='Request sent! Artem will confirm your lesson by email.', book_taken='That time has just been taken. Please pick another one.', book_err='The calendar is not responding. Message me on WhatsApp, just below.', book_load='Loading times…',
  whatsapp='Message on WhatsApp',
  wa_text='Hi Artem, your lessons interest me. Could we discuss the details?',
  email_toggle='Write by email', email_from='Your email', email_subject='Subject', email_body='Message',
  email_send='Send email', email_sending='Sending…',
  email_success='Email sent. Thanks — Artem will reply soon.',
  email_error='Could not send. Please try again or use WhatsApp.',
  preset_subject='Bass lessons — BassMastery', reply_label='Reply-to email',
  zone_title='Bass lessons around Lausanne', zone_intro='Students welcome from Lausanne and the whole region:',
  info_title='At a glance',
  info=[('map-pin','Where','At my place in Pully, right next to Lausanne, or I come to you. Online bass lessons too. Students welcome from all over the canton of Vaud.'),
        ('wallet','Price','CHF 60 for a one-hour lesson.'),
        ('bar-chart-3','Levels','From your very first lesson to advanced.'),
        ('music','Styles','Jazz, funk, fusion, metal, rock, improvisation, solo bass.'),
        ('languages','Languages','Lessons in English, French or Russian.')],
  bio_title="Hi, I'm Artem!",
  bio=["Whether you've never picked up a bass before or you're looking to refine your skills, I'm here to help you find your groove. With over 20 years of experience as a musician, I've had the chance to play on big stages and record albums. Now, I want to share that passion with you.",
       "My approach is simple: we go at your own pace. If you're a beginner, we'll cover the basics to get you comfortable with the instrument. If you already have some experience, we'll explore more advanced techniques to make your playing fluid and expressive. We'll do all this while playing the music you love — my lessons are always tailored to your interests, whether you want to cover your favorite songs or compose your own basslines.",
       "Beyond technique, we'll work on essentials like ear training and mindset. Learning music can sometimes feel intimidating, which is why I strive to create a comfortable, pressure-free environment where you can overcome mental blocks and simply enjoy the musical journey.",
       "I truly believe everyone has musical potential waiting to be tapped into. If this approach resonates with you, don't hesitate to send me a quick message so we can chat about your goals!"],
  other_title='Guitar and finger drumming too',
  other_text="Bass is my speciality. But if you want to start guitar or finger drumming (drum pad), I'll teach you the basics: first chords and rhythms, playing in time, your first songs — a solid foundation to build on.",
  faq_title='Frequently asked questions',
  faq=[("Where do the bass lessons take place?","At my place in Pully, right next to Lausanne, or at your home: I travel around the Lausanne area and the canton of Vaud, Switzerland. Message me and we'll find a place and time that suit you."),
       ("Do you offer online bass lessons?","Yes. Online bass lessons are done by video call, at the same price: handy if you live far from Lausanne."),
       ("How much does a bass lesson cost?","CHF 60 for a one-hour lesson."),
       ("Are the bass lessons also for adults?","Yes. You can start bass at any age, and we go at your pace."),
       ("Bass lessons for beginners: can I start from zero?","Yes. We start with the basics — holding the instrument, rhythm, first bass lines — and you play real songs from the beginning."),
       ("Which styles can we work on?","Jazz, funk, fusion, metal, rock, improvisation and solo bass. We always start from the music you love."),
       ("Do you teach other instruments?","Bass is my speciality. I also teach guitar and finger drumming (drum pad) basics for beginners."),
       ("Which language are the lessons in?","English, French or Russian, whichever you prefer."),
       ("How do I get started?","Book a date directly in the calendar on this page, or message me on WhatsApp or by email to talk about your goals.")],
  service_names=['Bass guitar lessons', 'Online bass lessons', 'Guitar lessons for beginners', 'Finger drumming (drum pad) lessons'],
  job='Bass guitar teacher',
 ),
 'ru': dict(
  file='promo-ru.html', locale='ru_RU',
  title='Уроки бас-гитары в Лозанне и Пюйи (Во) | Артём Молодцов',
  desc="Преподаватель бас-гитары в Пюйи, рядом с Лозанной (кантон Во, Швейцария). Уроки для начинающих и продолжающих: джаз, фанк, метал, рок, импровизация. 60 франков в час, в Пюйи, с выездом к ученику или онлайн.",
  eyebrow='BassMastery · Артём Молодцов',
  h1='Уроки бас-гитары в Лозанне и Пюйи',
  sub='Преподаватель бас-гитары в кантоне Во — начинающие, взрослые, продолжающие',
  video_title='Артём — преподаватель бас-гитары в Лозанне, демо',
  categories='Стили и видео',
  cats=[('jazz-funk','Джаз / Фанк'),('fusion','Фьюжн'),('metal','Метал'),('rock','Рок'),('exercices','Упражнения'),('jam','Джем / Импровизация'),('bass-seul','Соло-бас')],
  book='Записаться', book_hint='60 минут · 60 франков · в Пюйи, у тебя дома или онлайн', book_name='Имя', book_mail='E-mail', book_note='Сообщение (не обязательно)', book_send='Записаться на это время', book_done='Заявка отправлена! Артём подтвердит урок письмом.', book_taken='Это время только что заняли. Выбери другое.', book_err='Календарь не отвечает. Напиши мне в WhatsApp, кнопка ниже.', book_load='Загружаю расписание…',
  whatsapp='Написать в WhatsApp',
  wa_text='Здравствуйте, Артём! Меня интересуют ваши уроки. Можем обсудить?',
  email_toggle='Написать на почту', email_from='Ваш e-mail', email_subject='Тема', email_body='Сообщение',
  email_send='Отправить письмо', email_sending='Отправка…',
  email_success='Письмо отправлено. Спасибо, Артём скоро ответит.',
  email_error='Не удалось отправить. Попробуйте ещё раз или напишите в WhatsApp.',
  preset_subject='Уроки бас-гитары — BassMastery', reply_label='E-mail для ответа',
  zone_title='Уроки бас-гитары вокруг Лозанны', zone_intro='Жду учеников из Лозанны и всего региона:',
  info_title='Коротко',
  info=[('map-pin','Где','У меня в Пюйи, рядом с Лозанной, или с выездом к ученику. Онлайн-уроки тоже. Жду учеников со всего кантона Во.'),
        ('wallet','Цена','60 франков (CHF) за урок в один час.'),
        ('bar-chart-3','Уровни','От самого первого урока до продвинутого уровня.'),
        ('music','Стили','Джаз, фанк, фьюжн, метал, рок, импровизация, соло-бас.'),
        ('languages','Языки','Уроки на русском, французском или английском.')],
  bio_title='Привет, я Артём!',
  bio=["Неважно, держишь ли ты бас впервые или хочешь отточить свой грув — я помогу. За плечами больше 20 лет опыта: большие сцены и записанные альбомы. Теперь я хочу делиться этим с тобой.",
       "Подход простой: идём в твоём темпе. Если ты начинаешь с нуля, разберём основы, чтобы освоиться с инструментом. Если опыт уже есть, займёмся более сложной техникой, чтобы игра стала свободной и выразительной. И всё это на музыке, которую ты любишь: уроки всегда подстроены под твой вкус — хочешь ли ты играть любимые песни или сочинять свои партии.",
       "Помимо техники мы работаем над слухом и настроем. Учиться музыке бывает страшновато, поэтому я стараюсь, чтобы на уроках было спокойно и без давления — чтобы уходили зажимы и оставалось удовольствие от игры.",
       "Я уверен, что музыкальные способности есть у каждого. Если такой подход тебе близок, напиши мне — обсудим твои цели!"],
  other_title='Гитара и фингер-драмминг тоже',
  other_text="Моя специализация — бас. Но если хочешь начать играть на гитаре или на драм-пэде (фингер-драмминг), я дам базу: первые аккорды и ритмы, игру в темп, первые песни — прочный фундамент.",
  faq_title='Частые вопросы',
  faq=[("Где проходят уроки бас-гитары?","У меня в Пюйи, рядом с Лозанной, или у тебя дома: выезжаю по Лозанне и кантону Во. Напиши мне, и мы подберём место и время."),
       ("Есть ли онлайн-уроки бас-гитары?","Да. Онлайн-уроки проходят по видеосвязи, цена та же: удобно, если ты живёшь далеко от Лозанны."),
       ("Сколько стоит урок бас-гитары?","60 франков (CHF) за урок в один час."),
       ("Уроки подходят взрослым?","Да. Начать играть на басу можно в любом возрасте, идём в твоём темпе."),
       ("Я никогда не играл на басу. Можно с нуля?","Да. Начинаем с основ — посадка, ритм, первые партии — и с самого начала играем настоящие песни."),
       ("Какие стили можно изучать?","Джаз, фанк, фьюжн, метал, рок, импровизацию и соло-бас. Всегда отталкиваемся от музыки, которую ты любишь."),
       ("Ты преподаёшь другие инструменты?","Моя специализация — бас. Ещё даю базу гитары и фингер-драмминга (драм-пэд) для начинающих."),
       ("На каком языке проходят уроки?","На русском, французском или английском — как тебе удобнее."),
       ("Как начать?","Выбери дату прямо в календаре на этой странице или напиши мне в WhatsApp или на почту, обсудим цели.")],
  service_names=['Уроки бас-гитары', 'Онлайн-уроки бас-гитары', 'Уроки гитары для начинающих', 'Уроки фингер-драмминга (драм-пэд)'],
  job='Преподаватель бас-гитары',
 ),
}

def e(s): return html.escape(s, quote=True)

def jsonld(lang, t):
    url = BASE + t['file']
    biz = BASE + '#bassmastery'
    return json.dumps({
      '@context': 'https://schema.org',
      '@graph': [
        {'@type': 'ProfessionalService', '@id': biz, 'name': 'BassMastery — Artem Molodtsov',
         'alternateName': 'BassMastery', 'description': t['desc'], 'url': url, 'image': OG_IMG,
         'telephone': '+' + PHONE, 'priceRange': 'CHF 60',
         'address': {'@type': 'PostalAddress', 'addressLocality': 'Pully', 'postalCode': '1009', 'addressRegion': 'VD', 'addressCountry': 'CH'},
         'geo': {'@type': 'GeoCoordinates', 'latitude': 46.5103, 'longitude': 6.6618},
         'areaServed': [{'@type': 'City', 'name': c} for c in CITIES] + [{'@type': 'AdministrativeArea', 'name': 'Canton de Vaud'}],
         'knowsLanguage': ['fr', 'en', 'ru'],
         'founder': {'@type': 'Person', '@id': BASE + '#artem', 'name': 'Artem Molodtsov', 'givenName': 'Artem', 'familyName': 'Molodtsov', 'jobTitle': t['job'],
                     'knowsAbout': ['Bass guitar', 'Jazz', 'Funk', 'Fusion', 'Metal', 'Rock', 'Improvisation'],
                     'knowsLanguage': ['fr', 'en', 'ru'], 'workLocation': {'@type': 'Place', 'name': 'Pully, Vaud, Switzerland'}},
         'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': t['categories'],
            'itemListElement': [{'@type': 'Offer', 'price': '60', 'priceCurrency': 'CHF', 'description': '60 min', 'itemOffered': {'@type': 'Service', 'name': n, 'areaServed': 'Lausanne, Pully, Vaud'}} for n in t['service_names']]},
         'contactPoint': {'@type': 'ContactPoint', 'contactType': 'customer service', 'telephone': '+' + PHONE, 'availableLanguage': ['French', 'English', 'Russian'],
                          'url': 'https://wa.me/' + PHONE}},
        {'@type': 'ReserveAction', 'name': t['book'], 'provider': {'@id': biz}, 'target': {'@type': 'EntryPoint', 'urlTemplate': url + '#book'}},
        {'@type': 'WebPage', '@id': url, 'url': url, 'name': t['title'], 'description': t['desc'], 'inLanguage': lang, 'about': {'@id': biz}},
        {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': lang,
         'mainEntity': [{'@type': 'Question', 'name': q.replace(' ', ' '), 'acceptedAnswer': {'@type': 'Answer', 'text': a.replace(' ', ' ')}} for q, a in t['faq']]},
      ]}, ensure_ascii=False, indent=1)

CHIP = 'inline-flex items-center gap-1.5 px-3 py-2 rounded-xl text-sm font-semibold bg-violet-600/20 text-violet-200 border border-violet-500/40 hover:bg-violet-600/30 hover:border-violet-400/60 transition-colors'
CARD = 'w-full rounded-2xl border border-slate-700 bg-slate-900/60 px-5 py-6'
LANG_ON = 'lang-btn-active px-3 py-1.5 rounded-lg text-xs font-bold uppercase tracking-widest border border-slate-600 text-slate-300 transition-colors'
LANG_OFF = 'px-3 py-1.5 rounded-lg text-xs font-bold uppercase tracking-widest border border-slate-600 text-slate-400 hover:text-slate-200 transition-colors'

def build(lang, t):
    from urllib.parse import quote
    url = BASE + t['file']
    wa = f"https://api.whatsapp.com/send?phone={PHONE}&text={quote(t['wa_text'])}"
    nav = '\n'.join(f'            <a href="./{T[l]["file"]}" hreflang="{l}" lang="{l}" class="{LANG_ON if l == lang else LANG_OFF}">{l.upper()}</a>' for l in T)
    cats = '\n'.join(f'                <a href="./promo/{slug}.html" class="{CHIP}">{e(name)}</a>' for slug, name in t['cats'])
    info = '\n'.join(f'''                <div class="flex gap-3"><i data-lucide="{ic}" class="w-5 h-5 mt-0.5 shrink-0 text-violet-300"></i><p><strong class="text-slate-100">{e(k)}.</strong> {e(v)}</p></div>''' for ic, k, v in t['info'])
    last = ' class="text-slate-200"'
    bio = '\n'.join(f'            <p{last if i == len(t["bio"]) - 1 else ""}>{e(p)}</p>' for i, p in enumerate(t['bio']))
    faq = '\n'.join(f'''            <details class="group border-t border-slate-700/70 py-3 first:border-t-0">
                <summary class="flex items-center justify-between gap-3 cursor-pointer list-none font-semibold text-slate-100"><h3 class="text-sm">{e(q)}</h3><i data-lucide="chevron-down" class="w-4 h-4 shrink-0 text-slate-400 transition-transform group-open:rotate-180"></i></summary>
                <p class="mt-2 text-sm text-slate-300 leading-relaxed">{e(a)}</p>
            </details>''' for q, a in t['faq'])
    zone = '\n'.join(f'                <li class="px-2.5 py-1 rounded-lg text-xs bg-slate-800/80 border border-slate-700 text-slate-300">{e(c)}</li>' for c in CITIES)
    js = json.dumps({k: t[k] for k in ('email_send', 'email_sending', 'email_success', 'email_error', 'preset_subject', 'wa_text', 'reply_label', 'book_done', 'book_taken', 'book_err')}, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <!-- [claude] Generated by maja/tools/build_promo.py — edit the texts there, not here. -->
    <title>{e(t['title'])}</title>
    <meta name="description" content="{e(t['desc'])}" />
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1" />
    <link rel="canonical" href="{url}" />
    <link rel="alternate" hreflang="fr" href="{BASE}promo.html" />
    <link rel="alternate" hreflang="en" href="{BASE}promo-en.html" />
    <link rel="alternate" hreflang="ru" href="{BASE}promo-ru.html" />
    <link rel="alternate" hreflang="x-default" href="{BASE}promo.html" />
    <meta name="geo.region" content="CH-VD" />
    <meta name="geo.placename" content="Pully, Lausanne" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="BassMastery" />
    <meta property="og:locale" content="{t['locale']}" />
    <meta property="og:title" content="{e(t['title'])}" />
    <meta property="og:description" content="{e(t['desc'])}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:image" content="{OG_IMG}" />
    <meta name="twitter:card" content="summary_large_image" />
    <script type="application/ld+json">
{jsonld(lang, t)}
    </script>
    <script src="./js/analytics-config.js"></script>
    <script src="./js/analytics.js"></script>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://unpkg.com/lucide@latest"></script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
      body {{ font-family: 'Inter', sans-serif; background-color: #0f172a; color: #e2e8f0; }}
      .lang-btn-active {{ background: rgba(124, 58, 237, 0.35); border-color: rgba(167, 139, 250, 0.55); color: #e9d5ff; }}
      /* booking button: gold, running lights, a shine passing over it */
      .jackpot {{ position: relative; width: 100%; padding: 9px; border-radius: 20px; background: linear-gradient(180deg, #b91c1c, #6b0f0f); box-shadow: 0 0 34px rgba(251, 191, 36, .45), 0 12px 28px rgba(0, 0, 0, .5); animation: jackpot-glow 1.6s ease-in-out infinite alternate; transition: transform .12s; }}
      .jackpot:active {{ transform: scale(.97); }}
      .jackpot::before {{ content: ''; position: absolute; inset: 0; border-radius: 20px; padding: 9px; background: radial-gradient(circle, #fff7cc 0 2px, #fbbf24 2.4px, transparent 3.4px) 0 0 / 15px 9px; -webkit-mask: linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0); mask: linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0); animation: jackpot-lights .7s steps(2) infinite; }}
      .jackpot span {{ position: relative; display: block; overflow: hidden; padding: 22px 12px; border-radius: 13px; font-size: 1.45rem; line-height: 1.15; font-weight: 800; letter-spacing: .05em; text-transform: uppercase; color: #4a1206; text-shadow: 0 1px 0 rgba(255, 255, 255, .55); background: linear-gradient(180deg, #fff3b0 0%, #fcd34d 38%, #f59e0b 62%, #fbbf24 100%); box-shadow: inset 0 2px 0 rgba(255, 255, 255, .8), inset 0 -4px 0 rgba(146, 64, 14, .45); }}
      .jackpot span::after {{ content: ''; position: absolute; top: 0; bottom: 0; left: -45%; width: 32%; transform: skewX(-20deg); background: linear-gradient(90deg, transparent, rgba(255, 255, 255, .85), transparent); animation: jackpot-shine 2.6s ease-in-out infinite; }}
      @keyframes jackpot-glow {{ to {{ box-shadow: 0 0 58px rgba(251, 191, 36, .8), 0 12px 28px rgba(0, 0, 0, .5); }} }}
      @keyframes jackpot-lights {{ to {{ background-position: 15px 0; }} }}
      @keyframes jackpot-shine {{ 55%, 100% {{ left: 125%; }} }}
      @media (prefers-reduced-motion: reduce) {{ .jackpot, .jackpot::before, .jackpot span::after {{ animation: none; }} }}
      summary::-webkit-details-marker {{ display: none; }}
    </style>
</head>
<body class="min-h-screen relative overflow-x-hidden">
    <div class="fixed top-0 left-0 w-full h-full overflow-hidden pointer-events-none z-0">
        <div class="absolute top-[-10%] left-[-10%] w-[50%] h-[50%] rounded-full bg-blue-900/20 blur-[100px]"></div>
        <div class="absolute bottom-[-10%] right-[-10%] w-[50%] h-[50%] rounded-full bg-violet-900/20 blur-[100px]"></div>
    </div>

    <main class="relative z-10 max-w-md mx-auto px-4 py-10 md:py-14 flex flex-col items-center gap-8">
        <nav class="w-full flex justify-end gap-2" aria-label="Language">
{nav}
        </nav>

        <header class="w-full text-center space-y-2">
            <p class="text-xs font-bold uppercase tracking-widest text-violet-400">{e(t['eyebrow'])}</p>
            <h1 class="text-2xl font-extrabold leading-tight text-transparent bg-clip-text bg-gradient-to-r from-slate-100 via-violet-200 to-blue-200">{e(t['h1'])}</h1>
            <p class="text-sm text-slate-400">{e(t['sub'])}</p>
        </header>

        <div class="w-full rounded-2xl overflow-hidden border border-slate-700 shadow-2xl shadow-violet-900/20 bg-black aspect-[9/16]">
            <iframe
                class="w-full h-full"
                src="https://www.youtube.com/embed/w5RbbqGoh0Q?rel=0&modestbranding=1"
                title="{e(t['video_title'])}"
                loading="lazy"
                frameborder="0"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
                allowfullscreen
            ></iframe>
        </div>

        <section class="w-full space-y-3">
            <h2 class="text-center text-xs font-bold uppercase tracking-widest text-slate-500">{e(t['categories'])}</h2>
            <div class="flex flex-wrap justify-center gap-2">
{cats}
            </div>
        </section>

        <div class="w-full space-y-3">
            <section id="book" class="w-full space-y-3 scroll-mt-4">
                <button type="button" id="book-open" aria-expanded="false" aria-controls="book-panel" data-track="booking_open" data-track-label="main_cta" class="jackpot"><span>{e(t['book'])}</span></button>
                <div id="book-panel" class="hidden w-full rounded-2xl border border-amber-400/40 bg-slate-900/70 p-4 space-y-3">
                <div id="book-days" style="scrollbar-width: thin; scrollbar-color: #475569 transparent" class="flex gap-2 overflow-x-auto pb-1"></div>
                <div id="book-times" class="grid grid-cols-4 gap-2"></div>
                <form id="book-form" class="hidden space-y-2">
                    <input id="book-name" required maxlength="60" autocomplete="given-name" placeholder="{e(t['book_name'])}" aria-label="{e(t['book_name'])}" class="w-full px-3 py-3 rounded-lg bg-slate-800 border border-slate-600 text-slate-100 text-base focus:outline-none focus:border-amber-400 focus:ring-1 focus:ring-amber-400" />
                    <input id="book-mail" type="email" required maxlength="120" autocomplete="email" placeholder="{e(t['book_mail'])}" aria-label="{e(t['book_mail'])}" class="w-full px-3 py-3 rounded-lg bg-slate-800 border border-slate-600 text-slate-100 text-base focus:outline-none focus:border-amber-400 focus:ring-1 focus:ring-amber-400" />
                    <input id="book-website" tabindex="-1" autocomplete="off" aria-hidden="true" class="hidden" />
                    <button id="book-send" type="submit" class="w-full px-6 py-4 rounded-xl font-semibold text-sm uppercase tracking-wide bg-gradient-to-r from-amber-500 to-orange-600 hover:from-amber-400 hover:to-orange-500 disabled:opacity-60 text-white border border-amber-300/30">{e(t['book_send'])}</button>
                </form>
                <p id="book-msg" role="status" class="text-center text-sm text-slate-300">{e(t['book_load'])}</p>
                </div>
            </section>

            <a
                id="whatsapp-cta"
                data-track="whatsapp_click"
                data-track-label="main_cta"
                href="{e(wa)}"
                target="_blank"
                rel="noopener noreferrer"
                class="inline-flex items-center justify-center gap-2 w-full px-6 py-4 rounded-xl font-semibold text-sm uppercase tracking-wide bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-500 hover:to-teal-500 text-white shadow-lg shadow-emerald-900/40 transition-all hover:scale-[1.02] active:scale-[0.98] border border-emerald-400/30"
            >
                <i data-lucide="message-circle" class="w-5 h-5"></i>
                <span>{e(t['whatsapp'])}</span>
            </a>

            <button
                type="button"
                id="email-toggle"
                data-track="email_open"
                data-track-label="main_cta"
                class="inline-flex items-center justify-center gap-2 w-full px-6 py-4 rounded-xl font-semibold text-sm uppercase tracking-wide bg-gradient-to-r from-violet-600 to-blue-600 hover:from-violet-500 hover:to-blue-500 text-white shadow-lg shadow-violet-900/40 transition-all hover:scale-[1.02] active:scale-[0.98] border border-violet-400/30"
            >
                <i data-lucide="mail" class="w-5 h-5"></i>
                <span>{e(t['email_toggle'])}</span>
                <i data-lucide="chevron-down" id="email-chevron" class="w-4 h-4 ml-1 transition-transform"></i>
            </button>

            <div id="email-form-panel" class="hidden w-full rounded-2xl border border-slate-700 bg-slate-900/70 p-4 space-y-3">
                <form id="email-form" class="space-y-3">
                    <div>
                        <label for="email-from" class="block text-xs font-semibold uppercase tracking-wide text-slate-400 mb-1.5">{e(t['email_from'])}</label>
                        <input type="email" id="email-from" required autocomplete="email" class="w-full px-3 py-2.5 rounded-lg bg-slate-800 border border-slate-600 text-slate-100 text-sm focus:outline-none focus:border-violet-500 focus:ring-1 focus:ring-violet-500" />
                    </div>
                    <div>
                        <label for="email-subject" class="block text-xs font-semibold uppercase tracking-wide text-slate-400 mb-1.5">{e(t['email_subject'])}</label>
                        <input type="text" id="email-subject" required value="{e(t['preset_subject'])}" class="w-full px-3 py-2.5 rounded-lg bg-slate-800 border border-slate-600 text-slate-100 text-sm focus:outline-none focus:border-violet-500 focus:ring-1 focus:ring-violet-500" />
                    </div>
                    <div>
                        <label for="email-body" class="block text-xs font-semibold uppercase tracking-wide text-slate-400 mb-1.5">{e(t['email_body'])}</label>
                        <textarea id="email-body" required rows="4" class="w-full px-3 py-2.5 rounded-lg bg-slate-800 border border-slate-600 text-slate-100 text-sm resize-y focus:outline-none focus:border-violet-500 focus:ring-1 focus:ring-violet-500">{e(t['wa_text'])}</textarea>
                    </div>
                    <button type="submit" id="email-send-btn" class="inline-flex items-center justify-center gap-2 w-full px-5 py-3 rounded-xl font-semibold text-sm uppercase tracking-wide bg-violet-600 hover:bg-violet-500 disabled:opacity-60 disabled:cursor-not-allowed text-white border border-violet-400/30 transition-colors">
                        <i data-lucide="send" class="w-4 h-4"></i>
                        <span id="email-send-label">{e(t['email_send'])}</span>
                    </button>
                    <p id="email-error-status" class="hidden text-center text-sm rounded-lg px-3 py-2 bg-red-900/40 text-red-200 border border-red-500/40"></p>
                </form>
                <p id="email-success-banner" class="hidden text-center text-sm rounded-lg px-4 py-4 bg-emerald-900/40 text-emerald-200 border border-emerald-500/40"></p>
            </div>
        </div>

        <section class="{CARD} space-y-3 text-sm text-slate-300 leading-relaxed">
            <h2 class="text-lg font-bold text-slate-100">{e(t['info_title'])}</h2>
{info}
        </section>

        <section id="bio-section" class="{CARD} space-y-4 text-sm text-slate-300 leading-relaxed">
            <h2 class="text-lg font-bold text-slate-100">{e(t['bio_title'])}</h2>
{bio}
        </section>

        <section class="{CARD} space-y-3 text-sm text-slate-300 leading-relaxed">
            <h2 class="text-lg font-bold text-slate-100">{e(t['other_title'])}</h2>
            <p>{e(t['other_text'])}</p>
        </section>

        <section id="zone" class="{CARD} space-y-3 text-sm text-slate-300 leading-relaxed">
            <h2 class="text-lg font-bold text-slate-100">{e(t['zone_title'])}</h2>
            <p>{e(t['zone_intro'])}</p>
            <ul class="flex flex-wrap gap-1.5">
{zone}
            </ul>
        </section>

        <section id="faq" class="{CARD}">
            <h2 class="text-lg font-bold text-slate-100 mb-2">{e(t['faq_title'])}</h2>
{faq}
        </section>

        <footer class="w-full text-center text-xs text-slate-500">BassMastery · Artem Molodtsov · Pully – Lausanne – Vaud</footer>
    </main>

    <script>
      const L = {js};
      const EMAIL_TO = 'e30goodman@gmail.com';
      const FORMSUBMIT_URL = `https://formsubmit.co/ajax/${{EMAIL_TO}}`;
      const $ = (id) => document.getElementById(id);
      const emailPanel = $('email-form-panel'), emailChevron = $('email-chevron'), emailForm = $('email-form');
      const emailFromInput = $('email-from'), emailSubjectInput = $('email-subject'), emailBodyInput = $('email-body');
      const emailSendBtn = $('email-send-btn'), emailErrorStatus = $('email-error-status'), emailSuccessBanner = $('email-success-banner');
      let emailSuccessTimer = null;

      const resetEmailPanel = () => {{
        if (emailSuccessTimer) {{ clearTimeout(emailSuccessTimer); emailSuccessTimer = null; }}
        emailForm.classList.remove('hidden');
        emailSuccessBanner.classList.add('hidden');
        emailErrorStatus.classList.add('hidden');
      }};
      const applyEmailPresets = () => {{ emailSubjectInput.value = L.preset_subject; emailBodyInput.value = L.wa_text; }};

      // booking: day -> time -> name + e-mail; Artem confirms, then the student gets an e-mail
      const API = '{BOOK_URL}', LANG = '{lang}', LOC = {{fr: 'fr-CH', en: 'en-GB', ru: 'ru-RU'}}[LANG];
      let slots = {{}}, day = null, slot = null;
      const say = (text, cls = 'text-slate-300') => {{ $('book-msg').textContent = text; $('book-msg').className = 'text-center text-sm ' + cls; }};
      const chip = (on) => 'shrink-0 px-3 py-2.5 rounded-xl text-sm font-semibold border transition-colors ' + (on ? 'bg-amber-500 border-amber-300 text-slate-900' : 'bg-slate-800 border-slate-600 text-slate-200');
      const button = (text, on, click) => {{ const b = document.createElement('button'); b.type = 'button'; b.className = chip(on); b.textContent = text; b.setAttribute('aria-pressed', on); b.onclick = click; return b; }};
      const draw = () => {{
        const x = $('book-days').scrollLeft;
        $('book-days').replaceChildren(...Object.keys(slots).map((d) => button(new Date(d + 'T12:00').toLocaleDateString(LOC, {{ weekday: 'short', day: 'numeric', month: 'short' }}), d === day, () => {{ day = d; slot = null; draw(); }})));
        $('book-days').scrollLeft = x;
        $('book-times').replaceChildren(...(slots[day] || []).map((h) => button(h, h === slot, () => {{ slot = h; draw(); say(''); }})));
        $('book-form').classList.toggle('hidden', !slot);
      }};
      const loadSlots = async (note) => {{
        try {{
          const r = await fetch(API + '/slots'); if (!r.ok) throw 0;
          slots = await r.json(); day = slots[day] ? day : Object.keys(slots)[0]; slot = null; draw(); say(note || '', 'text-amber-300');
        }} catch (_) {{ $('book-days').replaceChildren(); $('book-times').replaceChildren(); say(L.book_err, 'text-amber-300'); }}
      }};
      new IntersectionObserver((e, o) => {{ if (e[0].isIntersecting) {{ o.disconnect(); loadSlots(); }} }}, {{ rootMargin: '600px' }}).observe($('book'));
      const toggleBook = () => {{ const shut = $('book-panel').classList.toggle('hidden'); $('book-open').setAttribute('aria-expanded', String(!shut)); }};
      $('book-open').addEventListener('click', toggleBook);
      if (location.hash === '#book') toggleBook();
      $('book-form').addEventListener('submit', async (event) => {{
        event.preventDefault(); $('book-send').disabled = true;
        try {{
          const r = await fetch(API + '/request', {{ method: 'POST', headers: {{ 'Content-Type': 'application/json' }}, body: JSON.stringify({{ slot: day + 'T' + slot, name: $('book-name').value, email: $('book-mail').value, website: $('book-website').value, lang: LANG }}) }});
          const j = await r.json();
          if (r.ok) {{
            if (typeof majaTrack === 'function') majaTrack('booking_request', {{ event_category: 'promo', event_label: LANG }});
            ['book-days', 'book-times', 'book-form'].forEach((i) => $(i).classList.add('hidden')); say(L.book_done, 'text-emerald-300 font-semibold py-3');
          }} else if (j.error === 'taken') await loadSlots(L.book_taken); else say(L.book_err, 'text-amber-300');
        }} catch (_) {{ say(L.book_err, 'text-amber-300'); }} finally {{ $('book-send').disabled = false; }}
      }});

      $('email-toggle').addEventListener('click', () => {{
        if (!emailPanel.classList.contains('hidden')) {{
          emailPanel.classList.add('hidden');
          emailChevron.classList.remove('rotate-180');
          resetEmailPanel();
          return;
        }}
        resetEmailPanel();
        emailPanel.classList.remove('hidden');
        emailChevron.classList.add('rotate-180');
        emailFromInput.focus();
      }});

      emailForm.addEventListener('submit', async (event) => {{
        event.preventDefault();
        const from = emailFromInput.value.trim(), subject = emailSubjectInput.value.trim(), body = emailBodyInput.value.trim();
        if (!from || !subject || !body) return;
        emailSendBtn.disabled = true;
        emailErrorStatus.classList.add('hidden');
        const sendLabel = $('email-send-label');
        sendLabel.textContent = L.email_sending;
        try {{
          const response = await fetch(FORMSUBMIT_URL, {{
            method: 'POST',
            headers: {{ 'Content-Type': 'application/json', 'Accept': 'application/json' }},
            body: JSON.stringify({{ email: from, _replyto: from, _subject: subject, message: `${{body}}\\n\\n---\\n${{L.reply_label}}: ${{from}}`, _captcha: 'false', _template: 'table' }})
          }});
          if (!response.ok) throw new Error('send failed');
          if (typeof majaTrack === 'function') majaTrack('email_submit', {{ event_category: 'promo', event_label: 'main_cta' }});
          emailForm.classList.add('hidden');
          emailSuccessBanner.textContent = L.email_success;
          emailSuccessBanner.classList.remove('hidden');
          emailSuccessTimer = setTimeout(() => {{
            emailPanel.classList.add('hidden');
            emailChevron.classList.remove('rotate-180');
            resetEmailPanel();
          }}, 5000);
          applyEmailPresets();
          emailFromInput.value = '';
        }} catch (_) {{
          emailErrorStatus.textContent = L.email_error;
          emailErrorStatus.classList.remove('hidden');
        }} finally {{
          emailSendBtn.disabled = false;
          sendLabel.textContent = L.email_send;
        }}
      }});

      lucide.createIcons();
    </script>
</body>
</html>
'''

if __name__ == '__main__':
    for lang, t in T.items():
        (OUT / t['file']).write_text(build(lang, t), encoding='utf-8')
        print('wrote', t['file'])
