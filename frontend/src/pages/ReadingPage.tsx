import { ScrollArea } from "@/components/ui/scroll-area"
import { Separator } from "@/components/ui/separator"

const ReadingPage = ({ baseUrl, imageCount, script }) => {
  const images = Array.from({ length: imageCount }, (_, i) => `${baseUrl}${i + 1}.png`);

  return (
    <div className="w-full h-screen flex overflow-hidden">
      <ScrollArea className="w-1/2 h-full p-4 border-r">
        <div className="flex flex-col gap-4">
          {images.map((src, idx) => (
            <img key={idx} src={src}></img>
          ))}
        </div>
      </ScrollArea>

      <Separator orientation="vertical" />

      <ScrollArea className="w-1/2 h-full p-6 text-lg leading-relaxed">
        <pre className="whitespace-pre-wrap font-sans text-right">{ script }</pre>
      </ScrollArea>
    </div>
  )
}

export default ReadingPage