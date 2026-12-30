from h2o_wave import main, app, Q, ui
@app("/course")
async def serve(q: Q):
    q.page["message"]=ui.markdown_card(box="1 1 4 2",title="AI School",content="Hello from Python!")
    await q.page.save()
