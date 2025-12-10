from rich.console import Console




class ColorConsole:
    console = Console()
    def __init__():
        pass

    @staticmethod
    def log_error(err: str):
        """ 控制台打印错误信息 """
        ColorConsole.console.print(f"[bold red]\[error] {err} [/]")

    # 输入大模型的message,输出content 和 callfunction的内容
    @staticmethod
    def log_llm(message):
        content = message.content
        sp = "-" * 30
        ColorConsole.console.print(f"\n\n[bold]{sp} AI Message {sp}[/]")
        ColorConsole.console.print(f"[blue bold]\[Content] {content}[/]")
        if message.tool_calls:
            for call in message.tool_calls:
                ColorConsole.console.print(f'[green bold]\[Call] tool name: {call["name"]}\n\[Call] tool args: {call["args"]}[/]')

    @staticmethod
    def log_tool(message):
        content = message.content
        sp = "-" * 30
        ColorConsole.console.print(f"\n\n[bold]{sp} Tool Message {sp}[/bold]")
        cs_temp = content.split('\n')
        cs = cs_temp[:5]
        cs = "\n".join(cs)
        if len(cs_temp) > 5:
            cs += "\n..."
        ColorConsole.console.print(f"[grey30 bold]\[Content] {cs}[/grey30 bold]")

    @staticmethod
    def log_system(content):
        ColorConsole.console.print(f"[bold yellow]\[info] {content} [/]")

    @staticmethod
    def log_tokens(message):
        # 统计某次调用花费
        in_m = 4e-6
        ca_m = 1e-6
        llm_m = 16e-6
        usage = getattr(message, "usage_metadata", None)

        if not usage:
            ColorConsole.console.print("\[LLM Stats] no usage info in last message")
            return 

        prompt = usage.get("input_tokens", 0)
        completion = usage.get("output_tokens", 0)
        cached = usage.get("input_tokens_details", {}).get("cached_tokens", 0)
        total = usage.get("total_tokens", prompt + completion)
        in_t = (prompt - cached) * in_m
        llm_t = completion * llm_m
        ca_t = cached * ca_m
        sp = "-" * 30
        ColorConsole.console.print(f"\n\n[bold]{sp} LLM Tokens {sp}[/bold]")
        ColorConsole.console.print(f"\[Input Tokens] {prompt}")
        ColorConsole.console.print(f"\[Output Tokens] {completion}")
        # ColorConsole.console.print(f"\[Cached Tokens] {cached}")
        ColorConsole.console.print(f"\[Total Tokens] {total}\n")