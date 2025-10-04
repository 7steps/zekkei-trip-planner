def convert_json_to_html(itinerary_json: Dict[str, Any]) -> str:
    """
    旅行プランのJSONオブジェクトを受け取り、WordPress投稿用のHTMLを生成します。
    """
    print("Executing convert_json_to_html to generate the final HTML output.") # 実行確認用のログ

    # 日ごとのカードHTMLを生成
    day_cards_html = ""
    for day_plan in itinerary_json.get("itinerary", []):
        # アクティビティのリストを生成
        activities_html = "".join(
            [f'<li>{act.get("description", "")}</li>' for act in day_plan.get("activities", [])]
        )
        
        # 食事のリストを生成
        meals_html = "".join(
            [f'<li><strong>{meal.get("type", "").upper()}</strong> - {meal.get("description", "")}</li>' for meal in day_plan.get("meals", [])]
        )

        day_cards_html += f"""
        <div class="day-card">
            <div class="day-card-header">
                <span class="day-pill">Day {day_plan.get('day', '')}</span>
                <span class="day-area">{day_plan.get('area', '')}</span>
            </div>
            <div class="day-card-content">
                <h3>{day_plan.get('theme', '')}</h3>
                <h4>🏨 宿泊施設</h4>
                <p><strong>{day_plan.get('accommodation', {}).get('name', '')}</strong> ({day_plan.get('accommodation', {}).get('location', '')})</p>
                <h4>🗺️ アクティビティ</h4>
                <ul>{activities_html}</ul>
                <h4>🍽️ 食事</h4>
                <ul>{meals_html}</ul>
            </div>
        </div>
        """

    # 全体を囲むHTMLとCSSを定義
    # CSSは外部ファイル化するか、<style>タグで直接埋め込む
    final_html = f"""
    <style>
        /* ご提示のCSSをここに貼り付け */
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            background-color: #f4f7f6;
            /* ... 以下略 ... */
        }}
        .day-card {{
            border: 1px solid #ddd;
            border-radius: 8px;
            /* ... 以下略 ... */
        }}
    </style>
    <body>
        <div class="container">
            <header class="main-header">
                <h1>{itinerary_json.get('summary', 'あなたのウェルネス旅行プラン')}</h1>
                <div class="brand-logo">Zekkei Resort</div>
            </header>
            <main>
                <section class="itinerary">
                    <h2>旅程詳細</h2>
                    <div class="day-list">
                        {day_cards_html}
                    </div>
                </section>
            </main>
            <footer class="main-footer">
                &copy; {2025} Zekkei Resort Inc. All Rights Reserved.
            </footer>
        </div>
    </body>
    """
    
    return final_html