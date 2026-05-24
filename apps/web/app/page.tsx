import { Button } from "@/components/ui/button";

export default function Home() {
  return (
    <main className="min-h-screen bg-background text-foreground">
      <section className="mx-auto flex min-h-screen max-w-5xl flex-col justify-center px-6 py-12">
        <p className="text-sm font-medium text-muted-foreground">SprintMind AI</p>
        <h1 className="mt-4 max-w-3xl text-4xl font-semibold tracking-normal sm:text-5xl">
          A clean foundation for an AI-powered task manager.
        </h1>
        <p className="mt-5 max-w-2xl text-base leading-7 text-muted-foreground">
          The app shell is ready for project, issue, sprint, and AI planning workflows.
        </p>
        <div className="mt-8">
          <Button>Open workspace</Button>
        </div>
      </section>
    </main>
  );
}
