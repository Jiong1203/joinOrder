"""
Flex Message 生成模組
"""
from linebot.models import FlexSendMessage, BubbleContainer, BoxComponent, TextComponent, ButtonComponent, URIAction


def generate_esm_flex_message(event, registrations):
    """
    生成 Event Status Message (ESM) Flex Message
    
    Args:
        event: Event 物件
        registrations: Registration 列表
    """
    # 分離正取和候補
    confirmed = [r for r in registrations if r.status == '正取']
    waitlist = [r for r in registrations if r.status == '候補']
    
    # 建立正取名單文字
    confirmed_list = '\n'.join([
        f"{i+1}. {r.user.display_name or r.user_id}"
        for i, r in enumerate(confirmed)
    ]) if confirmed else '（尚無報名）'
    
    # 建立候補名單文字
    waitlist_list = '\n'.join([
        f"{r.position}. {r.user.display_name or r.user_id}"
        for r in sorted(waitlist, key=lambda x: x.position or 999)
    ]) if waitlist else '（無候補）'
    
    # 建立 Flex Message
    bubble = BubbleContainer(
        body=BoxComponent(
            layout='vertical',
            contents=[
                TextComponent(
                    text=event.title,
                    weight='bold',
                    size='xl',
                    wrap=True
                ),
                TextComponent(
                    text=f"日期：{event.event_date}",
                    margin='md'
                ),
                TextComponent(
                    text=f"時間：{event.event_time or '未設定'}",
                    margin='sm'
                ),
                TextComponent(
                    text=f"地點：{event.location or '未設定'}",
                    margin='sm'
                ),
                TextComponent(
                    text=f"狀態：{event.status}",
                    margin='md',
                    weight='bold',
                    color='#1DB446'
                ),
                TextComponent(
                    text=f"名額：{len(confirmed)}/{event.max_participants}",
                    margin='sm'
                ),
                TextComponent(
                    text="【正取名單】",
                    weight='bold',
                    margin='md'
                ),
                TextComponent(
                    text=confirmed_list,
                    margin='sm',
                    wrap=True
                ),
                TextComponent(
                    text="【候補名單】",
                    weight='bold',
                    margin='md'
                ),
                TextComponent(
                    text=waitlist_list,
                    margin='sm',
                    wrap=True
                )
            ]
        ),
        footer=BoxComponent(
            layout='vertical',
            contents=[
                ButtonComponent(
                    style='primary',
                    color='#1DB446',
                    action=URIAction(
                        label='查看最新名單',
                        uri='line://app/action?action=refresh_list'
                    )
                )
            ]
        )
    )
    
    return FlexSendMessage(alt_text=f'{event.title} - 活動狀態', contents=bubble)

