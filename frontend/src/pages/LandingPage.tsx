import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

const LandingPage = ({ url, setUrl, handleSubmit }) => {
  return (
    <div className="min-h-screen flex flex-col items-center justify-center p-6 space-y-6">
      <h1 className="text-6xl font-bold" style={{ fontFamily: "Super Gossip" }}>Manga Manhwa Assistant</h1>

      <div className="flex w-full max-w-xl gap-2">
        <Input
          placeholder="Paste URL here..."
          value={url}
          onChange={(e) => setUrl(e.target.value)}
        />
        <Button onClick={handleSubmit}>Process</Button>
      </div>
    </div>
  )
}

export default LandingPage