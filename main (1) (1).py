import telebot
from telebot import types
import webbrowser
webbrowser.open('https://t.me/v3Python')


token = '8493241557:AAFBQguApF0BdKOKC0z7l7XqE79TnNgvDjE'

bot = telebot.TeleBot(token)

@bot.message_handler(commands=['r','read'])

def r(rr):
	id = rr.from_user.id
	if str(id) == '7543403052':
		with open('users.text','r',) as f:
			f.read()
			f.readline()
			f.readlines()
		with open('band.text','r') as ff:
			ff.read()
			ff.readline()
			ff.readlines()
		bot.send_message(rr.chat.id,text='تم قراءة الملفات')
	else:
		pass
@bot.message_handler(commands=['a','admen','admn'])
def ad(adm):
	jk.from_user.id
	if jk == '7543403052':
		a1 = types.InlineKeyboardButton('الغاء حضر',callback_data='a1')
		a2 = types.InlineKeyboardButton('حظر عضو')
		a3 = types.InlineKeyboardButton('احصائيات')
		a = types.InlineKeyboardMarkup(row_width=3)
		a.add(a1,a2,a3)
		bot.send_message(adm.chat.id,text='مطورييي العزيز تاج راسي')
	else:
		bot.send_message(adm.chat.id,text='لست ادمن في البوت!!')
@bot.message_handler(commands=['start'])
def ss(tr):
	ban = open('band.text','r').read()
	jk.from_user.id
	if jk in ban:
		bot.send_message(tr.chat.id,text='انت محضور من استخدام البوت راجع المطور !')
	else:
		pass
	if jk == 'ايديك':
		a1 = types.InlineKeyboardButton('الغاء حضر',callback_data='a1')
		a2 = types.InlineKeyboardButton('حظر عضو')
		a3 = types.InlineKeyboardButton('احصائيات')
		a = types.InlineKeyboardMarkup(row_width=3)
		a.add(a1,a2,a3)
		bot.send_message(tr.chat.id,text='مطورييي العزيز تاج راسي')
	else:
		bot.send_message(tr.chat.id,text='لست ادمن في البوت!!')
	id = tr.from_user.id
	if bot.get_chat_member('@يوزر قناتك',id).status == 'left' or bot.get_chat_member('يوزر قناتك الثانيه بدون @',id).status == 'left':
		ch1 = types.InlineKeyboardButton('اسم قناتك وليس اليوزر',ulr = 't.me/يوزر قناتك بدون @')
		ch2 = types.InlineKeyboardButton('اسم قناتك ايضاً',ulr = 't.me/يوزر قناتك الثانه بدون@')
		ch = types.InlineKeyboardMarkup(row_width=2)
		ch.add(ch1,ch2)
		bot.send_message(tr.chat.id,text='''<strong>
• عذراً عزيزي 
• يجب عليك الاشتراك في قناة المطور أولا
• اشترك ثم ارسل ⦗ /start  ⦘
 — — — — — — — — —
@S_O_F3		
		
		</strong>''',parse_mode='html',reply_markup=ch)
	else:
		id=tr.from_user.id
		file = open('users.text','r').read()
		if not id in file:
			with open('users.text','aw') as ff:
				ff.write(id + '\n')
		else:
			pass
		b1 = types.InlineKeyboardButton('هنا تحط اسم الزر',callback_data='b1')
		b2 = types.InlineKeyboardButton('اسم الزر الثاني',callback_data='b2')
		b = types.InlineKeyboardMarkup(row_width=2)
		b.add(b1,b2)
		bot.send_message(dam.chat.id,text='''<string>
اهلا بك في اقوى بوت ازرار

مطور البوت : @يوزر حسابك

اختر من الازرار تحت
		
		</string>''',parse_mode='html',reply_markup=b)
@bot.callback_query_handler(func=lambda call : True)
def ss(call):
	if call.data == 'b1':
		k = types.InlineKeyboardButton('بوت الازرار الافضل',ulr = 't.me/يوزر بوتك')
		kk = types.InlineKeyboardButton('رجعوع',callback_data='kk')
		ll = types.InlineKeyboardMarkup(row_width=2)
		ll.add(k,kk)
		m1 = bot.edit_message_text(chat_id=call.message.chat.id,message_id=call.message.message_id,text='''<strong>
		
بوت الازرار الأفضل في العالم		
		</strong>''',reply_markup=ll)
	elif call.data == 'b2':
		k = types.InlineKeyboardButton('بوت الازرار الافضل',ulr = 't.me/يوزر  بوتك')
		kk = types.InlineKeyboardButton('رجعوع',callback_data='kk')
		ll = types.InlineKeyboardMarkup(row_width=2)
		ll.add(k,kk)
		m1 = bot.edit_message_text(chat_id=call.message.chat.id,message_id=call.message.message_id,text='''<strong>
		
بوت الازرار الأفضل في العالم		
		</strong>''',reply_markup=ll)
	elif call.data == 'b3':
		k = types.InlineKeyboardButton('اسم الزر',ulr = 't.me/يوزر  بوتك')
		kk = types.InlineKeyboardButton('رجعوع',callback_data='kk')
		ll = types.InlineKeyboardMarkup(row_width=2)
		ll.add(k,kk)
		m1 = bot.edit_message_text(chat_id=call.message.chat.id,message_id=call.message.message_id,text='''<strong>
		
بوت الازرار الأفضل في العالم		
		</strong>''',reply_markup=ll)	
	elif call.data == 'kk':
		b1 = types.InlineKeyboardButton('هنا تحط اسم الزر',callback_data='b1')
		b2 = types.InlineKeyboardButton('اسم الزر الثاني',callback_data='b2')
		b = types.InlineKeyboardMarkup(row_width=2)
		b.add(b1,b2)
		bot.send_message(call.chat.id,text='''<string>
اهلا بك في اقوى بوت ازرار

مطور البوت : @يوزر حسابك

اختر من الازرار تحت
		
		</string>''',parse_mode='html',reply_markup=b)
	elif call.data == 'a1':
		back = types.InlineKeyboardButton('الغاء',callback_data='back')
		kg = types.InlineKeyboardMarkup(row_width=2)
		kg.add(back)
		
		a = bot.edit_message_text(chat_id=call.message.chat.id,message_id=call.message.message_id,text='''<strong>
		
ارسل ايدي العظو المحضور		
		</strong>''',reply_markup=kg,parse_mode='html')
	bot.register_next_step_handler(a,s)
	if call.data == 'a2':
		back = types.InlineKeyboardButton('الغاء',callback_data='back')
		kg = types.InlineKeyboardMarkup(row_width=2)
		kg.add(back)
		
		n = bot.edit_message_text(chat_id=call.message.chat.id,message_id=call.message.message_id,text='''<strong>
		
ارسل ايدي المراد حظره	
		</strong>''',reply_markup=kg,parse_mode='html')
	bot.register_next_step_handler(n,x)
	if call.data == 'a3':
		back = types.InlineKeyboardButton('الغاء',callback_data='back')
		kg = types.InlineKeyboardMarkup(row_width=2)
		kg.add(back)
		with open('users.text','a') as f:
			o = f.readlines()
			us = len(o)
		with open('users.text','a') as ff:
			s = ff.readlines()
			cc = len(s)
		n = bot.edit_message_text(chat_id=call.message.chat.id,message_id=call.message.message_id,text='''<strong>
		
		
مرحبًا بك في قسم الإحصائيات 📊

• المستخدمون:

- العدد الإجمالي للمستخدمين: {us}
- عدد المستخدمين في الخاص: {us}
- عدد القنوات والمجموعات: {us}
- عدد المحظورين: {band}
		</strong>''',reply_markup=kg,parse_mode='html')
	elif call.data == 'back':
		a1 = types.InlineKeyboardButton('الغاء حضر',callback_data='a1')
		a2 = types.InlineKeyboardButton('حظر عضو')
		a3 = types.InlineKeyboardButton('احصائيات')
		a = types.InlineKeyboardMarkup(row_width=3)
		a.add(a1,a2,a3)
		bot.send_message(tr.chat.id,text='مطورييي العزيز تاج راسي')
def s(tt):
	pass
def x(rr):
	pass			