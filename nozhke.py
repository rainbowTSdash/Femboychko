from random import choice
from telethon.tl.types import MessageMediaPhoto
from .. import loader, utils

@loader.tds
class Nozhke(loader.Module):
    """Модуль для поиска ножичек."""
    strings = {
        "name": "Nozhke",
        "_cls_doc": (
            "Скидывает ножки фембоев"
        ),
        "fetching": (
            "<b>Ищу вкусные ножки...</b>"
        ),
        "no_photos": (
            "<b>❌ Не удалось найти фото в канале.</b>"
        ),
        "error": (
            "<b>❌ Ошибка: {}</b>"
        )
    }

    async def ножкиcmd(self, message):
        """Отправляет случайную фотку ножек из канала."""
        channel = "@femboychko"
        await utils.answer(message, self.strings("fetching"))

        try:
            entity = await self.client.get_entity(channel)
            messages = await self.client.get_messages(entity, limit=100)
            photos = [msg for msg in messages if isinstance(msg.media, MessageMediaPhoto)]

            if not photos:
                await utils.answer(message, self.strings("no_photos"))
                return

            random_photo = choice(photos)
            photo_file = await self.client.download_media(random_photo.media)
            await self.client.send_file(
                message.peer_id,
                photo_file,
                caption="<b>вот, ваши ножки</b>"
            )

        except Exception as e:
            await utils.answer(
                message,
                self.strings("error").format(str(e))
          )
