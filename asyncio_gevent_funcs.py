"""مولّد تلقائياً — مكتبة asyncio_gevent لـ APL.

مكتبة asyncio_gevent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asyncio_gevent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNCIO_GEVENT_FUNCS = {
    "اسينسيو_جيفينت_جيفينت_لوب_اسينك_واتشير_اسينك_واتشير": "asyncio_gevent.gevent_loop.async_watcher.AsyncWatcher",
    "اسينسيو_جيفينت_جيفينت_لوب_اسينك_واتشير_اسينك_واتشير_سيند": "asyncio_gevent.gevent_loop.async_watcher.AsyncWatcher.send",
    "اسينسيو_جيفينت_جيفينت_لوب_تشيلد_واتشير_تشيلد_واتشير": "asyncio_gevent.gevent_loop.child_watcher.ChildWatcher",
    "اسينسيو_جيفينت_جيفينت_لوب_تيمير_واتشير_تيمير_واتشير": "asyncio_gevent.gevent_loop.timer_watcher.TimerWatcher",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_اسينك": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.async_",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_بريبار": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.prepare",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_تشيك": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.check",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_تشيلد": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.child",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_تيمير": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.timer",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_حالة": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.stat",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_حدّث_نو": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.update_now",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_ديستروي": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.destroy",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_ديكريس_ريف": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.decrease_ref",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_رينيت": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.reinit",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_سيجنال": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.signal",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_شغّل": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.run",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_شغّل_رد_نداء": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.run_callback",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_شغّل_رد_نداء_ثريدساف": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.run_callback_threadsafe",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_فورك": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.fork",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_كلوسينج_فد": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.closing_fd",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_نو": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.now",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_هاندل_خطأ": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.handle_error",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_يدل": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.idle",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_ينستال_سيجتشلد": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.install_sigchld",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_ينكريس_ريف": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.increase_ref",
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_يو": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.io",
    "اسينسيو_جيفينت_جيفينت_لوب_رد_نداء_رد_نداء": "asyncio_gevent.gevent_loop.callback.Callback",
    "اسينسيو_جيفينت_جيفينت_لوب_رد_نداء_رد_نداء_أغلق": "asyncio_gevent.gevent_loop.callback.Callback.close",
    "اسينسيو_جيفينت_جيفينت_لوب_رد_نداء_رد_نداء_إيقاف": "asyncio_gevent.gevent_loop.callback.Callback.stop",
    "اسينسيو_جيفينت_جيفينت_لوب_رد_نداء_رد_نداء_شغّل": "asyncio_gevent.gevent_loop.callback.Callback.run",
    "اسينسيو_جيفينت_جيفينت_لوب_ريف_ميكسين_ريف_ميكسين": "asyncio_gevent.gevent_loop.ref_mixin.RefMixin",
    "اسينسيو_جيفينت_جيفينت_لوب_سيجنال_واتشير_سيجنال_واتشير": "asyncio_gevent.gevent_loop.signal_watcher.SignalWatcher",
    "اسينسيو_جيفينت_جيفينت_لوب_فورك_واتشير_فورك_واتشير": "asyncio_gevent.gevent_loop.fork_watcher.ForkWatcher",
    "اسينسيو_جيفينت_جيفينت_لوب_مونكي_جيل_مونكي_جيل": "asyncio_gevent.gevent_loop.monkey_jail.MonkeyJail",
    "اسينسيو_جيفينت_جيفينت_لوب_واتشير_واتشير": "asyncio_gevent.gevent_loop.watcher.Watcher",
    "اسينسيو_جيفينت_جيفينت_لوب_واتشير_واتشير_إيقاف": "asyncio_gevent.gevent_loop.watcher.Watcher.stop",
    "اسينسيو_جيفينت_جيفينت_لوب_واتشير_واتشير_بدء": "asyncio_gevent.gevent_loop.watcher.Watcher.start",
    "اسينسيو_جيفينت_جيفينت_لوب_يو_واتشير_يو_واتشير": "asyncio_gevent.gevent_loop.io_watcher.IoWatcher",
    "اسينسيو_جيفينت_يفينت_لوب_بوليسي_يفينت_لوب_بوليسي": "asyncio_gevent.event_loop_policy.EventLoopPolicy",
    "اسينسيو_جيفينت_يفينت_لوب_يفينت_لوب": "asyncio_gevent.event_loop.EventLoop",
    "اسينسيو_جيفينت_يفينت_لوب_يفينت_لوب_شغّل_فوريفير": "asyncio_gevent.event_loop.EventLoop.run_forever",
}

ASYNCIO_GEVENT_CONSTS = {
    "اسينسيو_جيفينت_جيفينت_لوب_جيفينت_لوب_جيفينت_لوب_ماكسبري": "asyncio_gevent.gevent_loop.gevent_loop.GeventLoop.MAXPRI",
    "اسينسيو_جيفينت_جيفينت_لوب_يو_واتشير_READ": "asyncio_gevent.gevent_loop.io_watcher.READ",
    "اسينسيو_جيفينت_جيفينت_لوب_يو_واتشير_WRITE": "asyncio_gevent.gevent_loop.io_watcher.WRITE",
}

IMPORT_MODULES = ['asyncio_gevent', 'asyncio_gevent.async_to_sync', 'asyncio_gevent.event_loop', 'asyncio_gevent.event_loop_policy', 'asyncio_gevent.future_to_greenlet', 'asyncio_gevent.gevent_loop.async_watcher', 'asyncio_gevent.gevent_loop.callback', 'asyncio_gevent.gevent_loop.child_watcher', 'asyncio_gevent.gevent_loop.fork_watcher', 'asyncio_gevent.gevent_loop.gevent_loop', 'asyncio_gevent.gevent_loop.io_watcher', 'asyncio_gevent.gevent_loop.monkey_jail', 'asyncio_gevent.gevent_loop.ref_mixin', 'asyncio_gevent.gevent_loop.signal_watcher', 'asyncio_gevent.gevent_loop.timer_watcher', 'asyncio_gevent.gevent_loop.watcher', 'asyncio_gevent.greenlet_to_future', 'asyncio_gevent.sync_to_async']
IMPORT_CHECK = r"(?<![\w.])(?:asyncio_gevent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNCIO_GEVENT_HELP = [
    "# asyncio_gevent - مكتبة asyncio_gevent للغة APL",
]

_ASYNCIO_GEVENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asyncio_gevent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNCIO_GEVENT_CONSTS:
        return ASYNCIO_GEVENT_CONSTS[word]
    if word in ASYNCIO_GEVENT_FUNCS:
        return ASYNCIO_GEVENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNCIO_GEVENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNCIO_GEVENT_TOKEN.sub(_asyncio_gevent_replace, text)
