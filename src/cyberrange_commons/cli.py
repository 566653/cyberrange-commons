import argparse, json
from .engine import list_scenarios, load_scenario, run_scenario

def main():
    parser=argparse.ArgumentParser(description="CyberRange Commons synthetic defensive training")
    sub=parser.add_subparsers(dest="command",required=True)
    listing=sub.add_parser("list"); listing.add_argument("--dir",default="scenarios")
    run=sub.add_parser("run"); run.add_argument("scenario"); run.add_argument("--out",default="-")
    args=parser.parse_args()
    if args.command=="list": print(json.dumps(list_scenarios(args.dir),indent=2))
    else:
        rendered=json.dumps(run_scenario(load_scenario(args.scenario)),indent=2,ensure_ascii=False)
        if args.out=="-": print(rendered)
        else:
            with open(args.out,"w",encoding="utf-8") as f: f.write(rendered+"\n")
            print(f"Result written to {args.out}")
    return 0

if __name__=="__main__": raise SystemExit(main())
